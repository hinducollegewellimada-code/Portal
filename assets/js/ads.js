/* AdSense loader. Reads window.WHC_ADS (adsense-config.js). Never runs on admin/portal pages. */
(function(){
  var c=window.WHC_ADS; if(!c||!c.enabled) return;
  if(!/^ca-pub-\d{10,20}$/.test(c.publisherId||"")) { console.warn("AdSense: invalid publisherId – ads not loaded."); return; }
  var m=document.createElement("meta"); m.name="google-adsense-account"; m.content=c.publisherId; document.head.appendChild(m);
  var s=document.createElement("script"); s.async=true; s.crossOrigin="anonymous";
  s.src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client="+encodeURIComponent(c.publisherId);
  document.head.appendChild(s);
  window.adsbygoogle=window.adsbygoogle||[];
  if(c.autoAds){ (window.adsbygoogle).push({google_ad_client:c.publisherId,enable_page_level_ads:true}); }
  document.querySelectorAll(".ad-slot[data-slot]").forEach(function(box){
    var id=(c.slots||{})[box.getAttribute("data-slot")]; if(!/^\d{6,15}$/.test(id||"")) return;
    var ins=document.createElement("ins"); ins.className="adsbygoogle"; ins.style.display="block";
    ins.setAttribute("data-ad-client",c.publisherId); ins.setAttribute("data-ad-slot",id);
    ins.setAttribute("data-ad-format","auto"); ins.setAttribute("data-full-width-responsive","true");
    box.appendChild(ins); box.classList.add("on");
    try{ (window.adsbygoogle=window.adsbygoogle||[]).push({}); }catch(e){}
  });
})();
