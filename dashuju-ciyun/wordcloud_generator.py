import jieba
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageDraw

# 1) 准备文本（可改为从文件读取）
text = """
这是一个示例文本，用于生成词云。我们希望过滤掉虚词和连词，比如的、了、和、is、the、and 等。
词云可以直观展示文本中最重要的词汇。
"""

# 2) 中文分词（英文会被当作整体词处理）
words = jieba.lcut(text)

# 3) 停用词（中文 + 英文）
stopwords = set([
    # 中文虚词常见列表（可根据需要扩展）
    "的", "了", "和", "是", "就", "都", "而", "及", "与", "给", "在", "有", "这", "那",
    "一个", "我们", "你们", "他们", "它", "它们", "我", "你", "他", "她", "您",
    "因为", "所以", "然后", "但是", "如果", "就", "还", "而且", "而是",
    # 英文虚词/连词
    "the", "and", "is", "in", "at", "of", "a", "to", "for", "with", "on", "that", "this", "it"
])

# 4) 过滤停用词
filtered_words = [w for w in words if w.strip() and w.lower() not in stopwords]

# 5) 创建椭圆mask
width, height = 800, 600
mask = np.zeros((height, width), dtype=np.uint8)
y, x = np.ogrid[:height, :width]
center_x, center_y = width // 2, height // 2
radius_x = width // 2 - 20
radius_y = height // 2 - 20
ellipse_mask = ((x - center_x) ** 2 / radius_x ** 2 + (y - center_y) ** 2 / radius_y ** 2) <= 1
mask[ellipse_mask] = 255

# 6) 生成词云（可自定义字体、颜色等）
wc = WordCloud(
    font_path=r"C:\Users\万木春\AppData\Local\Microsoft\Windows\Fonts\simhei.ttf",
    width=800,
    height=600,
    background_color="white",
    stopwords=stopwords,
    contour_width=3,
    contour_color="steelblue",
    mask=mask
)

wc.generate(" ".join(filtered_words))

# 7) 显示并保存图片
plt.figure(figsize=(10, 7))
plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.tight_layout()
plt.savefig("wordcloud.png", dpi=200)
plt.show()