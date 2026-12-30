# TikToh

鸿蒙（HarmonyOS NEXT）短视频客户端。本仓库**仅用于分发安装包与更新日志**，不提供源码。

---

## 📢 重要声明

- **本项目仅用于学习和研究目的，不得用于任何商业用途。**
- TikToh 是一款**非官方的第三方视频浏览器**，仅提供浏览视频的能力，**不提供也不分发任何视频内容**；视频内容及账号服务均由对应平台提供，相关名称、商标及内容的权利归各自权利人所有。
- 本软件与字节跳动、TikTok、抖音及其关联公司**无任何隶属、授权、合作或其他关联关系**，不代表上述平台；抖音版为非官方第三方客户端。
- 本软件**不旨在替代官方客户端，也没有能力替代**官方客户端。功能通过抖音与 TikTok Web 端公开 API 实现，包括视频浏览、用户主页查看、评论阅读、消息通知等**只读**功能。

---

## 📦 下载与安装

**推荐：使用轻启商店。** [轻启官网](https://quietstart.store/) · [官网下载](https://quietstart.store/#download) · [详细安装教程](https://quietstart.store/guide)

### 下载最新版本

以下下载直链由 GitHub Actions 根据各项目 Release 的真实安装包自动更新：TikToh 发版时刷新，每 6 小时检查第三方工具。若最新 Release 不再提供对应平台的安装包，将显示官方发布页；小白调试助手 Android 版取最近仍提供 APK 的正式版本，而不是误用桌面端版本。

<!-- BEGIN RELEASE DOWNLOADS -->

| 软件 | 平台 | 最新下载直链 |
| --- | --- | --- |
| TikToh | HarmonyOS | [TikToh-0.5.6-unsigned.app.hap](https://github.com/DUDUXXR2/tiktoh/releases/download/v0.5.6/TikToh-0.5.6-unsigned.app.hap) |
| 轻启商店 | HarmonyOS | [quietstart-installer-0.5.5-unsigned.hap](https://github.com/thx853068675-dev/QSStore/releases/download/v0.5.5/quietstart-installer-0.5.5-unsigned.hap) |
| 小白调试助手 | Windows | [hap_installer-Windows-3.1.0.zip](https://github.com/likuai2010/auto-installer/releases/download/3.1.0/hap_installer-Windows-3.1.0.zip) |
| 小白调试助手 | macOS | [hap_installer-Mac-3.1.0.zip](https://github.com/likuai2010/auto-installer/releases/download/3.1.0/hap_installer-Mac-3.1.0.zip) |
| 小白调试助手 | Android（最近有 APK 的稳定版本） | [hap_instaler-android-2.5.0.apk](https://github.com/likuai2010/auto-installer/releases/download/2.5.0/hap_instaler-android-2.5.0.apk) |
| HoKit | Windows x64 | [HoKit-win-x64-2.2.0.exe](https://github.com/yabi-zzh/HoKit/releases/download/v2.2.0/HoKit-win-x64-2.2.0.exe) |
| HoKit | macOS Apple 芯片（arm64） | [HoKit-mac-arm64-2.2.0.dmg](https://github.com/yabi-zzh/HoKit/releases/download/v2.2.0/HoKit-mac-arm64-2.2.0.dmg) |
| HoKit | macOS Intel（x64） | [HoKit-mac-x64-2.2.0.dmg](https://github.com/yabi-zzh/HoKit/releases/download/v2.2.0/HoKit-mac-x64-2.2.0.dmg) |
| HoKit | Linux x86_64（AppImage） | [HoKit-linux-x86_64-2.2.0.AppImage](https://github.com/yabi-zzh/HoKit/releases/download/v2.2.0/HoKit-linux-x86_64-2.2.0.AppImage) |
| HoKit | Linux amd64（Debian/Ubuntu） | [HoKit-linux-amd64-2.2.0.deb](https://github.com/yabi-zzh/HoKit/releases/download/v2.2.0/HoKit-linux-amd64-2.2.0.deb) |

<!-- END RELEASE DOWNLOADS -->

发布页备用入口：[TikToh](https://github.com/DUDUXXR2/tiktoh/releases/latest) · [轻启商店](https://github.com/thx853068675-dev/QSStore/releases/latest) · [小白调试助手](https://github.com/likuai2010/auto-installer/releases/latest) · [HoKit](https://github.com/yabi-zzh/HoKit/releases/latest)。

### 安装包说明

TikToh 面向 HarmonyOS NEXT，GitHub 提供**未签名安装包**。按实际包类型选择操作：

| 安装包 | 如何处理 |
| --- | --- |
| 单模块 HAP（如 `TikToh-<版本>-unsigned.hap`） | 直接导入轻启商店或签装工具，无需解压。 |
| App Pack（`.app` / `.app.hap`） | 若安装工具不支持直接导入 App Pack，先解压并取出入口 HAP（通常为 `entry-default.hap`）。 |

签名证书及私钥（`.p12`、`.cer`、`.p7b` 等）不随安装包分发。请使用自己的华为开发者账号及匹配目标设备的签名。

---

## 怎么安装

### 方式一：轻启商店（推荐）

轻启商店已提供官网、客户端下载和完整教程，支持通过电脑或安卓手机完成首次签装，之后可在鸿蒙设备上按客户端提示安装和更新应用。

1. 打开 **[轻启商店官方安装教程](https://quietstart.store/guide)**，先在鸿蒙设备上按教程开启开发者模式。
2. 打开 **[轻启商店官网下载](https://quietstart.store/#download)**，选择自己使用的鸿蒙、Android、Windows 或 macOS 客户端，跟随教程完成首次签装。
3. 安装好鸿蒙端轻启商店后，下载上表中最新的 TikToh 未签名包。
4. 在轻启商店中选择或导入安装包，根据提示确认签装。首次签名可能需要在客户端登录华为开发者账号并授权。

> 没有电脑？参考官网教程的 Android 签装路线。连接、配对、签名或安装遇到问题，查看 [官方常见问题](https://quietstart.store/guide#faq)。覆盖更新时保留已有应用数据，若签名不匹配，请先核实证书和版本，不要直接卸载旧版。

### 方式二：小白调试助手（电脑或 Android）

1. 按上方下载表获取对应系统安装包，Windows/macOS 解压，Android 安装 APK。
2. 按工具官方说明，用 USB 数据线或支持的无线调试方式连接鸿蒙设备；Android 有线连接需支持 OTG。
3. 在工具中选择 TikToh 的 HAP，使用自己的签名授权完成安装。需要首次部署轻启商店时，也可选择上表中的轻启商店 HAP。

工具使用说明见 [小白调试助手项目主页](https://github.com/likuai2010/auto-installer)。

### 方式三：HoKit 可视化签名

1. 在上方下载表选择适合电脑系统和架构的 HoKit 安装包。
2. 打开 [HoKit 项目主页](https://github.com/yabi-zzh/HoKit) 查看最新使用说明。
3. 连接鸿蒙设备，在「应用重签名」中导入 TikToh HAP，根据工具提示登录华为开发者账号、选择对应证书与 Profile，完成签名。
4. 使用 HoKit 的安装工具或 `hdc install` 安装已签名的 HAP。

### 方式四：DevEco Studio / 命令行签名（开发者）

1. 使用 [DevEco Studio](https://developer.huawei.com/consumer/cn/deveco-studio/) 配置个人的 HarmonyOS SDK、开发者证书和调试 Profile（需匹配 TikToh 包名和目标设备）。
2. 单模块 HAP 不必解压；App Pack 先提取入口 HAP。
3. 按 [华为官方开发文档](https://developer.huawei.com/consumer/cn/doc/) 使用 SDK 配套的签名工具完成签名，然后连接开启调试的目标设备。

```bash
hdc list targets
hdc install entry-signed.hap
```

---

## 应用内更新

客户端启动时会匿名请求本仓库的 latest Release：

```
GET https://api.github.com/repos/DUDUXXR2/tiktoh/releases/latest
```

- 有更高版本 → 弹窗展示 **Release 说明正文** 与下载入口；
- 勾选「不再提示此版本」后，同版本不再打扰，出了新版本仍会提示；
- 网络不通 / API 限流 → 静默失败，不影响使用。

因此**本仓库必须是 public**，private 仓库的匿名请求会一直 401。

---

## 版本记录

见 [Releases](../../releases)。

发版约定：

- tag 用纯版本号 `0.1.1`（客户端会去掉 `v` 前缀再比较）；
- Release 正文写人话的更新说明，它会原样显示在应用内更新弹窗里；
- 仅发布未签名安装包，具体文件以最新 Release 的实际资产为准。
