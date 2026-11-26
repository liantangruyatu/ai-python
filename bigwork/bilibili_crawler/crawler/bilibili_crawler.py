import requests
import time
import datetime
import logging
from typing import List, Dict, Any

class BilibiliCrawler:
    def __init__(self, cookie: str = None):
        self.base_url = "https://api.bilibili.com"
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            "Accept": "application/json, text/plain, */*",
            "Origin": "https://www.bilibili.com",
            "Referer": "https://www.bilibili.com/"
        }
        if cookie:
            self.headers["Cookie"] = cookie
        self.logger = logging.getLogger(__name__)
    
    def _make_request(self, url, params=None, max_retries=3):
        retries = 0
        while retries < max_retries:
            try:
                response = requests.get(url, headers=self.headers, params=params)
                
                if response.status_code == 412:
                    self.logger.error("Rate limit exceeded (412). Please use a valid cookie for higher rate limits.")
                    return None
                
                response.raise_for_status()
                return response
            except requests.exceptions.RequestException as e:
                self.logger.error(f"Error making request: {e}")
                retries += 1
                if retries < max_retries:
                    self.logger.info(f"Retrying ({retries}/{max_retries})...")
                    time.sleep(2 ** retries)  # 指数退避
                else:
                    self.logger.error("Max retries reached")
                    return None
    
    def search_videos(self, keyword: str, per_page: int = 20, max_pages: int = 25) -> List[Dict[str, Any]]:
        videos = []
        page = 1
        
        while page <= max_pages:
            url = f"{self.base_url}/x/web-interface/search/type"
            params = {
                "search_type": "video",
                "keyword": keyword,
                "page": page,
                "per_page": per_page,
                "order": "totalrank"
            }
            
            response = self._make_request(url, params)
            if not response:
                self.logger.warning(f"Failed to get response for page {page}, stopping")
                break
            
            data = response.json()
            if data.get("code") != 0:
                self.logger.error(f"API error: {data.get('message')}")
                break
            
            result = data.get("data", {})
            video_items = result.get("result", [])
            
            if not video_items:
                self.logger.info(f"No more results on page {page}")
                break
            
            for item in video_items:
                if isinstance(item, dict):
                    video_data = {
                        "aid": item.get("aid"),
                        "bvid": item.get("bvid"),
                        "title": item.get("title", "").replace("<em class=\"keyword\">", "").replace("</em>", ""),
                        "author": item.get("author", ""),
                        "description": item.get("description", ""),
                        "pic": item.get("pic", ""),
                        "play": item.get("play", 0),
                        "video_review": item.get("video_review", 0),
                        "favorites": item.get("favorites", 0),
                        "tag": item.get("tag", ""),
                    }
                    videos.append(video_data)
            
            self.logger.info(f"Page {page}: found {len(video_items)} videos, total: {len(videos)}")
            page += 1
            time.sleep(1.5)
        
        return videos
    
    def get_video_details(self, aid: int) -> Dict[str, Any]:
        url = f"{self.base_url}/x/web-interface/view"
        params = {
            "aid": aid
        }
        response = self._make_request(url, params)
        if response:
            data = response.json()
            if data.get("code") == 0:
                return data.get("data", {})
        return {}
    
    def get_video_comments(self, aid: int, per_page: int = 20) -> List[Dict[str, Any]]:
        url = f"{self.base_url}/x/v2/reply"
        params = {
            "aid": aid,
            "pn": 1,
            "ps": per_page,
            "sort": 2  # 按热度排序
        }
        response = self._make_request(url, params)
        if response:
            data = response.json()
            if data.get("code") == 0:
                return data.get("data", {}).get("replies", [])
        return []
    
    def crawl_videos(self, keyword: str, max_videos: int = 500) -> List[Dict[str, Any]]:
        videos = []
        
        # 搜索视频
        self.logger.info(f"Searching for videos with keyword: {keyword}")
        search_results = self.search_videos(keyword, max_pages=5)
        
        # 限制视频数量
        search_results = search_results[:max_videos]
        
        # 获取每个视频的详细信息
        for i, video in enumerate(search_results):
            aid = video.get("aid") or video.get("id")
            if not aid:
                continue
                
            self.logger.info(f"Crawling video {i+1}/{len(search_results)}: {video.get('title')}")
            
            # 获取视频详情
            details = self.get_video_details(aid)
            
            # 获取视频评论
            comments = self.get_video_comments(aid, per_page=10)
            
            # 构建完整的视频数据
            full_video_data = {
                **video,
                **details,
                "comments": comments
            }
            
            videos.append(full_video_data)
            time.sleep(2)  # 增加请求间隔
        
        return videos
    
    def crawl_recent_videos(self, days: int = 30) -> List[Dict[str, Any]]:
        videos = []
        # 热门关键词
        keywords = ["热门", "科技", "游戏", "娱乐", "生活"]
        
        for keyword in keywords:
            videos.extend(self.crawl_videos(keyword, max_videos=10))
            time.sleep(2)
        
        # 去重
        unique_videos = []
        seen_aids = set()
        for video in videos:
            aid = video.get("aid") or video.get("id")
            if aid and aid not in seen_aids:
                seen_aids.add(aid)
                unique_videos.append(video)
        
        return unique_videos
