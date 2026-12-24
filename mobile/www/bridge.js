/* 帝国扩张 · Android 原生桥接（仅打包时注入，主 HTML 保持单文件不变） */
(function () {
  var CAP = window.Capacitor;
  if (!CAP || typeof CAP.isNativePlatform !== "function" || !CAP.isNativePlatform()) return;
  window.__EE_NATIVE__ = true;

  function getPlugin(name) {
    return (CAP.Plugins && CAP.Plugins[name]) ||
      (window.CapacitorPlugins && window.CapacitorPlugins[name]) ||
      (typeof CAP.registerPlugin === "function" ? CAP.registerPlugin(name) : null);
  }

  function notify(msg) {
    try { if (typeof window.toast === "function") window.toast(msg); } catch (e) {}
  }

  // Android WebView 中 <a download> 不会落盘：改为写入缓存并呼出系统分享/保存
  window.downloadJsonObject = async function (obj, fileName) {
    var json = JSON.stringify(obj, null, 2);
    try {
      var FS = getPlugin("Filesystem");
      var Share = getPlugin("Share");
      if (!FS || !Share) throw new Error("原生文件插件未就绪");
      var res = await FS.writeFile({ path: fileName, data: json, directory: "Cache", encoding: "utf8" });
      var uri = (res && res.uri) || "";
      try {
        var u = await FS.getUri({ path: fileName, directory: "Cache" });
        if (u && u.uri) uri = u.uri;
      } catch (e) {}
      if (!uri) throw new Error("无法获取文件地址");
      await Share.share({ title: fileName, text: "帝国扩张地图文件", url: uri, dialogTitle: "保存或分享地图" });
      return fileName;
    } catch (err) {
      notify("导出失败：" + (err && err.message ? err.message : "未知错误"));
      return fileName;
    }
  };

  // 禁用长按选中与系统文本选择菜单，避免触屏误触
  document.addEventListener("contextmenu", function (e) { e.preventDefault(); }, false);
})();
