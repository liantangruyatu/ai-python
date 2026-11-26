import requests
from bs4 import BeautifulSoup
import time
import random

class DoubanBookSpider:
    def __init__(self):
        # 初始化请求头，模拟浏览器访问
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
    
    def get_book_info(self, book_url):
        """
        获取单本书籍的信息
        :param book_url: 书籍详情页URL
        :return: 书籍信息字典
        """
        try:
            # 发送请求，添加随机延迟避免反爬
            time.sleep(random.uniform(1, 3))
            response = requests.get(book_url, headers=self.headers)
            response.encoding = 'utf-8'
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # 获取书籍名字
                book_name = soup.find('span', property='v:itemreviewed').text.strip() if soup.find('span', property='v:itemreviewed') else '未知'
                
                # 获取书籍作者
                author_info = soup.find('div', class_='subject clearfix').find_all('span', class_='pl')
                author = '未知'
                for span in author_info:
                    if '作者' in span.text:
                        author = span.find_next_sibling().text.strip().replace('\n', '').replace(' ', '')
                        break
                
                # 获取书籍简介
                intro_div = soup.find('div', class_='intro')
                intro = ''
                if intro_div:
                    intro_p = intro_div.find_all('p')
                    intro = '\n'.join([p.text.strip() for p in intro_p])
                
                return {
                    '书名': book_name,
                    '作者': author,
                    '简介': intro
                }
            else:
                print(f"请求失败，状态码: {response.status_code}")
                return None
        except Exception as e:
            print(f"获取书籍信息时出错: {str(e)}")
            return None
    
    def get_books_from_list(self, list_url, page=1):
        """
        从书籍列表页获取多本书籍信息
        :param list_url: 书籍列表页URL
        :param page: 页码
        :return: 书籍信息列表
        """
        books = []
        try:
            # 构建完整URL
            if 'page=' in list_url:
                list_url = list_url.split('page=')[0] + f'page={page}'
            else:
                list_url = list_url + f'?page={page}'
            
            print(f"正在请求: {list_url}")
            
            # 发送请求
            time.sleep(random.uniform(1, 3))
            response = requests.get(list_url, headers=self.headers)
            response.encoding = 'utf-8'
            
            print(f"响应状态码: {response.status_code}")
            
            if response.status_code == 200:
                # 保存响应内容用于调试
                with open('debug.html', 'w', encoding='utf-8') as f:
                    f.write(response.text)
                print("响应内容已保存到 debug.html")
                
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # 获取书籍列表
                book_items = soup.find_all('tr', class_='item')
                print(f"找到 {len(book_items)} 本书籍")
                
                for item in book_items:
                    # 获取书籍详情页链接
                    book_link = item.find('a', class_='nbg')['href']
                    print(f"获取书籍链接: {book_link}")
                    # 获取书籍信息
                    book_info = self.get_book_info(book_link)
                    if book_info:
                        books.append(book_info)
                        print(f"已获取书籍: {book_info['书名']}")
            else:
                print(f"请求列表页失败，状态码: {response.status_code}")
                print(f"响应内容: {response.text[:500]}...")
        except Exception as e:
            print(f"获取书籍列表时出错: {str(e)}")
            import traceback
            traceback.print_exc()
        
        return books
    
    def save_to_file(self, books, filename='douban_books.txt'):
        """
        将书籍信息保存到文件
        :param books: 书籍信息列表
        :param filename: 保存文件名
        """
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                for i, book in enumerate(books, 1):
                    f.write(f"第{i}本书:\n")
                    f.write(f"书名: {book['书名']}\n")
                    f.write(f"作者: {book['作者']}\n")
                    f.write(f"简介: {book['简介']}\n")
                    f.write("-" * 50 + "\n")
            print(f"书籍信息已保存到 {filename}")
        except Exception as e:
            print(f"保存文件时出错: {str(e)}")

if __name__ == "__main__":
    spider = DoubanBookSpider()
    
    # 示例：获取豆瓣读书热门榜单
    list_url = 'https://book.douban.com/top250'
    
    print("开始获取豆瓣书籍信息...")
    # 限制获取前5本书籍，避免反爬限制
    books = []
    try:
        # 首先获取书籍列表
        time.sleep(random.uniform(1, 3))
        response = requests.get(list_url + '?page=1', headers=spider.headers)
        response.encoding = 'utf-8'
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            book_items = soup.find_all('tr', class_='item')[:5]  # 只获取前5本书
            print(f"准备获取 {len(book_items)} 本书籍")
            
            for i, item in enumerate(book_items):
                try:
                    book_link = item.find('a', class_='nbg')['href']
                    print(f"获取第 {i+1} 本书: {book_link}")
                    book_info = spider.get_book_info(book_link)
                    if book_info:
                        books.append(book_info)
                        print(f"成功获取: {book_info['书名']}")
                except Exception as e:
                    print(f"获取单本书籍时出错: {str(e)}")
                    continue
        else:
            print(f"请求列表页失败，状态码: {response.status_code}")
    except Exception as e:
        print(f"获取书籍列表时出错: {str(e)}")
    
    if books:
        print(f"共获取到 {len(books)} 本书籍信息")
        spider.save_to_file(books)
    else:
        print("未获取到书籍信息")
