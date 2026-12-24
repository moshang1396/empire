# 帝国扩张

一款单文件 Canvas 策略扩张游戏，纯前端、零外部依赖、离线可玩。所有游戏逻辑、样式与地图数据均内联在 `index.html` 中。

## 直接游玩

用浏览器打开 `index.html` 即可开始，无需安装或构建。

- 玩法：闯关、创意工坊、我的地图（自建地图与导入/导出）
- 四档人机难度：简单 / 一般 / 困难 / 地狱，与闯关同步；困难及以上玩家占领资源点过半时多路 AI 结盟
- 特殊地块：村庄、马场、箭塔、集市、圣地、磨坊、铁匠铺、渔港占领后沿用原建筑并随等级放大、带势力配色与分级增益
- 手机触屏与桌面键鼠均可操作，空格键暂停，`F11` 全屏

## 目录结构

```
index.html              游戏完整源码（单文件，等价于本地版.html）
build_icons.py          生成应用图标（PNG / ICO）
setup_android.py        配置 Android 图标、启动屏与构建镜像
desktop/                Electron 桌面端与 NSIS 单文件打包配置
mobile/                 Capacitor 6 Android 工程与原生导出桥接
```

## 构建安装包

### Windows 免安装单文件 exe

```bash
cd desktop
npm install
npm run build                 # 产出 dist/desktop/win-unpacked
# 将 win-unpacked 内容复制到 desktop/app/，主 exe 改名为 EmpireExpansion.exe
makensis installer.nsi        # 产出单文件 EmpireExpansion.exe
```

### Android APK

```bash
cd mobile
npm install
npx cap sync android
# 首次发布前用 keytool 生成 android/app/ee-release.keystore，并在 app/build.gradle 配置签名
cd android
./gradlew assembleRelease     # 产出 app/build/outputs/apk/release/app-release.apk
```

`mobile/www/bridge.js` 是 Android 原生适配：把网页端 `<a download>` 改为写入应用缓存并呼出系统分享面板，以便在手机上保存或分享地图文件。

## 安全说明

`ee-release.keystore`（Android 发布签名私钥）及 `node_modules`、构建输出、日志均已通过 `.gitignore` 排除，**请勿将签名密钥提交到公开仓库**。签名密钥丢失将导致无法为已安装用户推送同签名更新，请自行离线备份。
