import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')

class DataManager:
    def __init__(self):
        if not os.path.exists(DATA_DIR):
            os.makedirs(DATA_DIR)
        self._init_data_files()

    def _get_file_path(self, category):
        return os.path.join(DATA_DIR, f'{category}.json')

    def _init_data_files(self):
        default_data = {
            'podcast': {
                'popular': [
                    {'id': 1, 'title': '《岩中花述》', 'host': '鲁豫', 'description': '鲁豫深度访谈，聆听女性成长故事', 'image': 'https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=600&h=400&fit=crop', 'ximalaya_link': 'https://www.ximalaya.com/album/51031256', 'xiaoyuzhou_link': 'https://www.xiaoyuzhoufm.com/podcast/6127861947513702', 'spotify_link': ''},
                    {'id': 2, 'title': '《忽左忽右》', 'host': '程衍樑', 'description': '文化、历史与社会的深度对话', 'image': 'https://images.unsplash.com/photo-1478760329108-5c3ed9d495a0?w=600&h=400&fit=crop', 'ximalaya_link': 'https://www.ximalaya.com/album/34907644', 'xiaoyuzhou_link': 'https://www.xiaoyuzhoufm.com/podcast/5e9a7e6f3e09a4a8045b2f0e', 'spotify_link': 'https://open.spotify.com/show/54V0q7B9sA6JxWK9zXaKXZ'},
                    {'id': 3, 'title': '《日谈公园》', 'host': '李叔、小伙子', 'description': '轻松幽默的文化闲谈', 'image': 'https://images.unsplash.com/photo-1511740531414-54521f80d693?w=600&h=400&fit=crop', 'ximalaya_link': 'https://www.ximalaya.com/album/25424740', 'xiaoyuzhou_link': 'https://www.xiaoyuzhoufm.com/podcast/5c1c5e0b4690a600103f3d7b', 'spotify_link': 'https://open.spotify.com/show/1Q5Xb4Z6tZV6e8L7m9sT3Q'},
                    {'id': 4, 'title': '《商业就是这样》', 'host': '秦朔', 'description': '商业观察与深度分析', 'image': 'https://images.unsplash.com/photo-1534796636912-3b95b3ab5986?w=600&h=400&fit=crop', 'ximalaya_link': 'https://www.ximalaya.com/album/50984662', 'xiaoyuzhou_link': 'https://www.xiaoyuzhoufm.com/podcast/60f7e4b45e7a1c00108c7e9e', 'spotify_link': ''},
                    {'id': 5, 'title': '《随机波动》', 'host': '傅适野、杨倩', 'description': '女性视角的新闻与评论', 'image': 'https://images.unsplash.com/photo-1495020689067-958852a7765e?w=600&h=400&fit=crop', 'ximalaya_link': 'https://www.ximalaya.com/album/49084840', 'xiaoyuzhou_link': 'https://www.xiaoyuzhoufm.com/podcast/5f0b9a9e6d1c8a00107f3a1b', 'spotify_link': 'https://open.spotify.com/show/0J5t5xZ3w5tQ7K4D7r2P7H'},
                    {'id': 6, 'title': '《早安英文》', 'host': '贝贝', 'description': '轻松学英语，每天进步一点点', 'image': 'https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=600&h=400&fit=crop', 'ximalaya_link': 'https://www.ximalaya.com/album/28881128', 'xiaoyuzhou_link': '', 'spotify_link': ''},
                    {'id': 7, 'title': '《谐星聊天会》', 'host': '阎鹤祥', 'description': '德云社相声演员的轻松脱口秀', 'image': 'https://images.unsplash.com/photo-1522202176988-66273c2fd55f?w=600&h=400&fit=crop', 'ximalaya_link': 'https://www.ximalaya.com/album/51030088', 'xiaoyuzhou_link': 'https://www.xiaoyuzhoufm.com/podcast/6127861947513703', 'spotify_link': ''},
                    {'id': 8, 'title': '《商业就是这样》', 'host': '秦朔', 'description': '商业观察与深度分析', 'image': 'https://images.unsplash.com/photo-1544551763-46a013bb70d5?w=600&h=400&fit=crop', 'ximalaya_link': 'https://www.ximalaya.com/album/50984662', 'xiaoyuzhou_link': 'https://www.xiaoyuzhoufm.com/podcast/60f7e4b45e7a1c00108c7e9e', 'spotify_link': ''}
                ],
                'api_links': {
                    'ximalaya': 'https://www.ximalaya.com',
                    'xiaoyuzhou': 'https://www.xiaoyuzhoufm.com',
                    'spotify': 'https://open.spotify.com'
                }
            },
            'movie': [
                {'id': 1, 'title': '《星际穿越》', 'description': '科幻经典，讲述人类探索宇宙的故事。', 'link': 'https://example.com/movie1', 'image': 'https://images.unsplash.com/photo-1534447677768-be436bb09401?w=600&h=400&fit=crop'},
                {'id': 2, 'title': '《肖申克的救赎》', 'description': '经典励志电影，讲述希望与自由的故事。', 'link': 'https://example.com/movie2', 'image': 'https://images.unsplash.com/photo-1485846234645-a62644f84728?w=600&h=400&fit=crop'},
                {'id': 3, 'title': '《寄生虫》', 'description': '奥斯卡获奖影片，探讨社会阶级问题。', 'link': 'https://example.com/movie3', 'image': 'https://images.unsplash.com/photo-1536440136628-849c177e76a1?w=600&h=400&fit=crop'},
                {'id': 4, 'title': '《寻梦环游记》', 'description': '温馨感人的动画电影，关于家庭和记忆。', 'link': 'https://example.com/movie4', 'image': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=600&h=400&fit=crop'},
                {'id': 5, 'title': '《教父》', 'description': '黑帮电影经典，讲述家族和权力的故事。', 'link': 'https://example.com/movie5', 'image': 'https://images.unsplash.com/photo-1518676590629-3dcbd9c5a5c9?w=600&h=400&fit=crop'},
                {'id': 6, 'title': '《泰坦尼克号》', 'description': '经典爱情电影，讲述跨越阶级的爱情故事。', 'link': 'https://example.com/movie6', 'image': 'https://images.unsplash.com/photo-1517776858309-1ae3a3a6c60c?w=600&h=400&fit=crop'}
            ],
            'game': {
                'categories': [
                    {'id': 1, 'name': '手游', 'description': '手机游戏推荐', 'image': 'https://images.unsplash.com/photo-1522273509478-d868855c324d?w=600&h=400&fit=crop'}, 
                    {'id': 2, 'name': '端游', 'description': '电脑游戏推荐', 'image': 'https://images.unsplash.com/photo-1542751371-adc38448a05e?w=600&h=400&fit=crop'}
                ],
                'regions': [
                    {'id': 1, 'name': '中国', 'description': '中国热门游戏', 'image': 'https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=600&h=400&fit=crop'},
                    {'id': 2, 'name': '美国', 'description': '美国热门游戏', 'image': 'https://images.unsplash.com/photo-1532619098148-546333d53328?w=600&h=400&fit=crop'},
                    {'id': 3, 'name': '欧洲', 'description': '欧洲热门游戏', 'image': 'https://images.unsplash.com/photo-1544551763-46a013bb70d5?w=600&h=400&fit=crop'},
                    {'id': 4, 'name': '澳洲', 'description': '澳洲热门游戏', 'image': 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=600&h=400&fit=crop'}
                ],
                'games': [
                    {'id': 1, 'title': '《赛博朋克2077》', 'description': '开放世界角色扮演游戏，讲述未来世界的故事。', 'link': 'https://example.com/game1', 'image': 'https://images.unsplash.com/photo-1635805737707-575885ab0820?w=600&h=400&fit=crop', 'category': '端游', 'region': '美国'},
                    {'id': 2, 'title': '《艾尔登法环》', 'description': '魂系动作角色扮演游戏，挑战你的技巧和耐心。', 'link': 'https://example.com/game2', 'image': 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=600&h=400&fit=crop', 'category': '端游', 'region': '欧洲'},
                    {'id': 3, 'title': '《星露谷物语》', 'description': '休闲农场模拟游戏，体验乡村生活。', 'link': 'https://example.com/game3', 'image': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=600&h=400&fit=crop', 'category': '端游', 'region': '全球'},
                    {'id': 4, 'title': '《英雄联盟》', 'description': '多人在线竞技游戏，全球最受欢迎的MOBA游戏。', 'link': 'https://example.com/game4', 'image': 'https://images.unsplash.com/photo-1560253023-3ec5d502959f?w=600&h=400&fit=crop', 'category': '端游', 'region': '全球'},
                    {'id': 5, 'title': '《塞尔达传说：王国之泪》', 'description': '开放世界冒险游戏，探索海拉鲁大陆。', 'link': 'https://example.com/game5', 'image': 'https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=600&h=400&fit=crop', 'category': '端游', 'region': '全球'},
                    {'id': 6, 'title': '《原神》', 'description': '开放世界角色扮演游戏，探索提瓦特大陆。', 'link': 'https://example.com/game6', 'image': 'https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=600&h=400&fit=crop', 'category': '手游', 'region': '中国'},
                    {'id': 7, 'title': '《王者荣耀》', 'description': '多人在线竞技手机游戏，MOBA类游戏。', 'link': 'https://example.com/game7', 'image': 'https://images.unsplash.com/photo-1551107696-a4b0c5a0d9a2?w=600&h=400&fit=crop', 'category': '手游', 'region': '中国'},
                    {'id': 8, 'title': '《和平精英》', 'description': '大逃杀类手机游戏，多人在线竞技。', 'link': 'https://example.com/game8', 'image': 'https://images.unsplash.com/photo-1536440136628-849c177e76a1?w=600&h=400&fit=crop', 'category': '手游', 'region': '中国'}
                ],
                'rankings': [
                    {'id': 1, 'name': '全球热门游戏', 'games': [1, 4, 6, 5, 2]},
                    {'id': 2, 'name': '中国热门游戏', 'games': [6, 7, 8, 4, 1]},
                    {'id': 3, 'name': '美国热门游戏', 'games': [1, 4, 2, 5, 3]}
                ]
            },
            'travel': {
                'destinations': [
                    {'id': 1, 'title': '日本京都', 'description': '千年古都，拥有众多历史遗迹和传统文化。', 'link': 'https://example.com/travel1', 'image': 'https://images.unsplash.com/photo-1493976040374-85c8e12f0c0e?w=600&h=400&fit=crop'},
                    {'id': 2, 'title': '意大利罗马', 'description': '永恒之城，古罗马文明的见证者。', 'link': 'https://example.com/travel2', 'image': 'https://images.unsplash.com/photo-1552832230-c0197dd311b5?w=600&h=400&fit=crop'},
                    {'id': 3, 'title': '泰国清迈', 'description': '泰北玫瑰，体验泰国传统文化和美食。', 'link': 'https://example.com/travel3', 'image': 'https://images.unsplash.com/photo-1512553258797-94d012bc87c9?w=600&h=400&fit=crop'},
                    {'id': 4, 'title': '新西兰皇后镇', 'description': '冒险之都，适合各种户外活动。', 'link': 'https://example.com/travel4', 'image': 'https://images.unsplash.com/photo-1507699622108-4be3abd695ad?w=600&h=400&fit=crop'},
                    {'id': 5, 'title': '希腊圣托里尼', 'description': '爱琴海上的明珠，蓝白相间的美丽岛屿。', 'link': 'https://example.com/travel5', 'image': 'https://images.unsplash.com/photo-1570077188670-e3a8d69ac5ff?w=600&h=400&fit=crop'},
                    {'id': 6, 'title': '中国丽江', 'description': '纳西族文化的代表，风景秀丽的古城。', 'link': 'https://example.com/travel6', 'image': 'https://images.unsplash.com/photo-1528181304800-259b08848526?w=600&h=400&fit=crop'}
                ],
                'guides': [
                    {'id': 1, 'title': 'Booking预订攻略', 'description': '如何使用Booking.com预订性价比高的酒店', 'link': 'https://example.com/booking-guide', 'image': 'https://images.unsplash.com/photo-1551632436-cbf8dd35adfa?w=600&h=400&fit=crop'},
                    {'id': 2, 'title': '携程预订攻略', 'description': '携程网使用指南，享受更多优惠', 'link': 'https://example.com/ctrip-guide', 'image': 'https://images.unsplash.com/photo-1564501049412-61c2a3083791?w=600&h=400&fit=crop'},
                    {'id': 3, 'title': '穷游攻略', 'description': '如何在预算有限的情况下环游世界', 'link': 'https://example.com/budget-guide', 'image': 'https://images.unsplash.com/photo-1488646953014-85cb44e25828?w=600&h=400&fit=crop'}
                ],
                'api_links': {
                    'booking': 'https://www.booking.com',
                    'ctrip': 'https://www.ctrip.com',
                    'qyer': 'https://www.qyer.com'
                }
            },
            'feminism': {
                'history': [
                    {'id': 1, 'title': '第一波女权运动', 'description': '19世纪末至20世纪初，主要争取女性选举权和基本权利。', 'image': 'https://images.unsplash.com/photo-1529107386315-e1a2ed48a620?w=600&h=400&fit=crop'},
                    {'id': 2, 'title': '第二波女权运动', 'description': '20世纪60-70年代，关注性别平等、reproductive rights等议题。', 'image': 'https://images.unsplash.com/photo-1573164713988-8665fc963095?w=600&h=400&fit=crop'},
                    {'id': 3, 'title': '第三波女权运动', 'description': '20世纪90年代至今，关注intersectionality和多样性。', 'image': 'https://images.unsplash.com/photo-1551836022-deb4988cc6c0?w=600&h=400&fit=crop'}
                ],
                'movies': [
                    {'id': 1, 'title': '《隐藏人物》', 'description': '讲述非洲裔女性在NASA的故事，展现性别和种族歧视。', 'link': 'https://example.com/feminism1', 'image': 'https://images.unsplash.com/photo-1524504388940-b1c1722653e1?w=600&h=400&fit=crop'},
                    {'id': 2, 'title': '《使女的故事》', 'description': 'dystopian剧，探讨女性权利被剥夺的社会。', 'link': 'https://example.com/feminism2', 'image': 'https://images.unsplash.com/photo-1522202176988-66273c2fd55f?w=600&h=400&fit=crop'},
                    {'id': 3, 'title': '《妇女参政论者》', 'description': '讲述英国女性争取选举权的故事。', 'link': 'https://example.com/feminism3', 'image': 'https://images.unsplash.com/photo-1529900748604-07564a03e7a6?w=600&h=400&fit=crop'},
                    {'id': 4, 'title': '《82年生的金智英》', 'description': '探讨韩国社会对女性的偏见和压力。', 'link': 'https://example.com/feminism4', 'image': 'https://images.unsplash.com/photo-1508214751196-bcfd4ca60f91?w=600&h=400&fit=crop'},
                    {'id': 5, 'title': '《性别为本》', 'description': '讲述Ruth Bader Ginsburg的故事，她为性别平等而战。', 'link': 'https://example.com/feminism5', 'image': 'https://images.unsplash.com/photo-1580489944761-15a19d654956?w=600&h=400&fit=crop'},
                    {'id': 6, 'title': '《弗里达》', 'description': '讲述墨西哥艺术家Frida Kahlo的生平，展现女性的力量。', 'link': 'https://example.com/feminism6', 'image': 'https://images.unsplash.com/photo-1516026672322-bc52d61a55d5?w=600&h=400&fit=crop'}
                ],
                'news': [
                    {'id': 1, 'title': '网易女权专栏：女性职场平等新进展', 'description': '探讨当前职场中女性面临的挑战与机遇', 'link': 'https://example.com/news1', 'source': '网易', 'date': '2026-04-27'},
                    {'id': 2, 'title': '国际妇女节特别报道：全球女权运动新趋势', 'description': '2026年国际妇女节全球活动回顾', 'link': 'https://example.com/news2', 'source': '联合国妇女署', 'date': '2026-03-08'},
                    {'id': 3, 'title': '科技行业女性代表：打破玻璃天花板', 'description': '成功女性科技工作者的故事与经验分享', 'link': 'https://example.com/news3', 'source': '科技日报', 'date': '2026-04-20'}
                ],
                'api_links': {
                    'netease': 'https://news.163.com/feminism',
                    'un_women': 'https://www.unwomen.org'
                }
            },
            'programming': [
                {'id': 1, 'title': 'Python官方文档', 'description': 'Python编程语言的官方文档，包含教程和参考资料。', 'link': 'https://docs.python.org/3/', 'image': 'https://images.unsplash.com/photo-1526379095098-d400fd0bf935?w=600&h=400&fit=crop'},
                {'id': 2, 'title': 'GitHub', 'description': '代码托管平台，学习开源项目和版本控制。', 'link': 'https://github.com/', 'image': 'https://images.unsplash.com/photo-1618401471353-b98afee0b2eb?w=600&h=400&fit=crop'},
                {'id': 3, 'title': 'Stack Overflow', 'description': '编程问答社区，解决编程问题的好帮手。', 'link': 'https://stackoverflow.com/', 'image': 'https://images.unsplash.com/photo-1461749280684-dccba630e2f6?w=600&h=400&fit=crop'},
                {'id': 4, 'title': 'MDN Web Docs', 'description': 'Web开发相关文档，包括HTML、CSS和JavaScript。', 'link': 'https://developer.mozilla.org/', 'image': 'https://images.unsplash.com/photo-1504639725590-34d0984388bd?w=600&h=400&fit=crop'},
                {'id': 5, 'title': 'LeetCode', 'description': '编程练习平台，提升算法和数据结构能力。', 'link': 'https://leetcode.com/', 'image': 'https://images.unsplash.com/photo-1504868584819-f8e8b4b6d7e3?w=600&h=400&fit=crop'},
                {'id': 6, 'title': 'Codecademy', 'description': '交互式编程学习平台，适合初学者。', 'link': 'https://www.codecademy.com/', 'image': 'https://images.unsplash.com/photo-1515879218367-8466d910aaa4?w=600&h=400&fit=crop'}
            ],
            'blog': {
                'title': '我的技术博客',
                'description': '分享计算机技术学习心得和项目经验。',
                'content': ['Python编程技巧', 'Web开发经验', '数据分析方法', '人工智能学习笔记'],
                'link': 'https://example.com/blog',
                'image': 'https://images.unsplash.com/photo-1499750310107-5fef28a66643?w=600&h=400&fit=crop'
            },
            'freelance': {
                'websites': [
                    {'id': 1, 'title': 'Upwork', 'description': '全球最大的自由职业平台，提供各种技能的工作机会。', 'link': 'https://www.upwork.com', 'image': 'https://images.unsplash.com/photo-1633356122544-f134324a6cee?w=600&h=400&fit=crop'},
                    {'id': 2, 'title': 'Fiverr', 'description': '以服务为中心的自由职业平台，适合各种创意和专业服务。', 'link': 'https://www.fiverr.com', 'image': 'https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=600&h=400&fit=crop'},
                    {'id': 3, 'title': '小红书', 'description': '中国知名内容平台，可分享自由职业经验和接单。', 'link': 'https://www.xiaohongshu.com', 'image': 'https://images.unsplash.com/photo-1581453904507-626ddb717f14?w=600&h=400&fit=crop'},
                    {'id': 4, 'title': '猪八戒网', 'description': '中国领先的服务众包平台，适合各类自由职业者。', 'link': 'https://www.zbj.com', 'image': 'https://images.unsplash.com/photo-1531403009284-440f080d1e12?w=600&h=400&fit=crop'}
                ],
                'blogs': [
                    {'id': 1, 'title': '自由职业者生存指南', 'description': '分享自由职业的经验、技巧和注意事项', 'author': '小明', 'link': 'https://example.com/blog1', 'image': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=600&h=400&fit=crop'},
                    {'id': 2, 'title': '数字游民生活方式', 'description': '如何一边旅行一边工作，实现地理自由', 'author': '小红', 'link': 'https://example.com/blog2', 'image': 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=600&h=400&fit=crop'},
                    {'id': 3, 'title': '自由职业者税务指南', 'description': '如何合理规划税务，最大化收入', 'author': '专家', 'link': 'https://example.com/blog3', 'image': 'https://images.unsplash.com/photo-1522273509478-d868855c324d?w=600&h=400&fit=crop'}
                ],
                'api_links': {
                    'xiaohongshu': 'https://www.xiaohongshu.com/api'
                }
            },
            'cooking': {
                'categories': [
                    {'id': 1, 'name': '中国特色菜', 'description': '传统中国菜系的做法'},
                    {'id': 2, 'name': '西餐', 'description': '西方菜系的做法'},
                    {'id': 3, 'name': '面包', 'description': '各种面包的制作方法'}
                ],
                'recipes': [
                    {'id': 1, 'title': '宫保鸡丁', 'description': '经典川菜，香辣可口', 'category': '中国特色菜', 'link': 'https://example.com/recipe1', 'image': 'https://images.unsplash.com/photo-1563245372-f17e16c817e3?w=600&h=400&fit=crop'},
                    {'id': 2, 'title': '糖醋排骨', 'description': '酸甜开胃，老少皆宜', 'category': '中国特色菜', 'link': 'https://example.com/recipe2', 'image': 'https://images.unsplash.com/photo-1563245372-f17e16c817e3?w=600&h=400&fit=crop'},
                    {'id': 3, 'title': '意大利面', 'description': '经典意式料理，简单美味', 'category': '西餐', 'link': 'https://example.com/recipe3', 'image': 'https://images.unsplash.com/photo-1513104890138-7c749659a591?w=600&h=400&fit=crop'},
                    {'id': 4, 'title': '牛排', 'description': '完美煎制的牛排，口感绝佳', 'category': '西餐', 'link': 'https://example.com/recipe4', 'image': 'https://images.unsplash.com/photo-1544025162-c2e86b507105?w=600&h=400&fit=crop'},
                    {'id': 5, 'title': '法式面包', 'description': '外酥内软的传统法棍', 'category': '面包', 'link': 'https://example.com/recipe5', 'image': 'https://images.unsplash.com/photo-1503631285924-e1544d37a050?w=600&h=400&fit=crop'},
                    {'id': 6, 'title': '全麦面包', 'description': '健康营养的全麦面包', 'category': '面包', 'link': 'https://example.com/recipe6', 'image': 'https://images.unsplash.com/photo-1592845345891-2261160c4734?w=600&h=400&fit=crop'}
                ]
            }
        }

        for category, data in default_data.items():
            file_path = self._get_file_path(category)
            if not os.path.exists(file_path):
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)

    def get_data(self, category):
        file_path = self._get_file_path(category)
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []

    def update_data(self, category, data):
        file_path = self._get_file_path(category)
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True

    def add_item(self, category, item):
        data = self.get_data(category)
        if isinstance(data, list):
            item['id'] = max([d.get('id', 0) for d in data], default=0) + 1
            data.append(item)
            self.update_data(category, data)
            return item
        elif isinstance(data, dict) and 'games' in data:
            item['id'] = max([d.get('id', 0) for d in data['games']], default=0) + 1
            data['games'].append(item)
            self.update_data(category, data)
            return item
        elif isinstance(data, dict) and 'recipes' in data:
            item['id'] = max([d.get('id', 0) for d in data['recipes']], default=0) + 1
            data['recipes'].append(item)
            self.update_data(category, data)
            return item
        return None

    def delete_item(self, category, item_id):
        data = self.get_data(category)
        if isinstance(data, list):
            data = [d for d in data if d.get('id') != item_id]
            self.update_data(category, data)
            return True
        elif isinstance(data, dict) and 'games' in data:
            data['games'] = [d for d in data['games'] if d.get('id') != item_id]
            self.update_data(category, data)
            return True
        elif isinstance(data, dict) and 'recipes' in data:
            data['recipes'] = [d for d in data['recipes'] if d.get('id') != item_id]
            self.update_data(category, data)
            return True
        return False

data_manager = DataManager()
