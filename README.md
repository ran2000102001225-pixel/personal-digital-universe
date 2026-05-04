# Qianyi

一个充满热情与探索精神的个人网站，致力于分享优质内容和有价值的资源。

## 技术栈

- **框架**: React 18 + TypeScript
- **路由**: React Router DOM
- **构建工具**: Create React App
- **样式**: CSS3 (自定义主题)

## 项目结构

```
src/
├── components/          # 可复用的 UI 组件
│   ├── Navbar.tsx       # 导航栏组件
│   ├── Footer.tsx       # 页脚组件
│   ├── CategoryCard.tsx # 分类卡片组件
│   ├── SearchBox.tsx    # 搜索框组件（支持语音输入）
│   ├── Clock.tsx        # 时钟组件
│   ├── NoteEditor.tsx   # 笔记编辑器组件
│   ├── NoteSidebar.tsx  # 笔记侧边栏组件
│   ├── StickerPanel.tsx # 便利贴面板组件
│   ├── ToolCard.tsx     # 工具卡片组件
│   └── LanguageCard.tsx # 语言卡片组件
├── pages/               # 页面组件
│   ├── Home.tsx         # 首页
│   ├── Writing.tsx      # 写作天地页面
│   ├── Language.tsx     # 语言学习页面
│   ├── Notes.tsx        # 笔记页面
│   ├── Finance.tsx      # 金融知识页面
│   ├── Werewolf.tsx     # 狼人杀/桌游页面
│   └── GenericPage.tsx  # 通用页面模板
├── data/                # 数据文件
│   └── data.json        # 所有硬编码数据
├── api/                 # API 接口管理
│   └── index.ts         # API 请求封装
├── hooks/               # 自定义 Hooks
│   ├── useNotes.ts      # 笔记相关 Hook
│   └── useTime.ts       # 时间相关 Hook
├── types/               # TypeScript 类型定义
│   └── index.ts         # 所有类型定义
├── styles/              # 样式文件
│   └── global.css       # 全局样式
├── App.tsx              # 主应用组件
└── index.tsx            # 应用入口
```

## 功能特性

### 📝 笔记模块
- 支持大标题、小标题、粗体、斜体、列表格式
- 自动存档功能（每2秒自动保存）
- 可拖动彩色便利贴（类似 MacBook 便利贴）
- 粉色背景 + 浅蓝色内容区域，无边框设计

### 🔍 全局搜索
- 支持 GitHub、Gemini、豆包、元宝、Google、百度等搜索引擎
- 语音输入功能
- 录音模式

### 🌍 语言学习
- 英语、法语、德语、西班牙语、粤语五个学习栏目
- 每个语言都有学习资源链接和学习小贴士

### 🎮 桌游世界
- 狼人杀、阿瓦隆、谁是卧底等在线桌游
- 点击即可直接游玩

### 💰 金融知识
- 基础金融知识介绍
- 股票平台推荐
- Mac 实用工具推荐
- 海外 App 开发指南

### ✍️ 写作天地
- 写作工具推荐（橙瓜码字、百灵码字等）
- 发布平台介绍
- 写作技巧分享
- 电子书资源链接

## 快速开始

### 安装依赖

```bash
npm install
```

### 开发模式

```bash
npm start
```

### 构建生产版本

```bash
npm run build
```

### 运行测试

```bash
npm test
```

## 配置说明

在 `.env` 文件中配置环境变量：

```env
REACT_APP_API_URL=http://localhost:5001
```

## 浏览器支持

- Chrome (推荐)
- Firefox
- Safari
- Edge

## 响应式设计

网站支持手机、平板和桌面端访问，采用响应式布局确保在不同设备上都能完美显示。
