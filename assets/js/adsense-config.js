/*
 * GOOGLE ADSENSE CONFIGURATION  —  the ONLY file you edit to turn ads on.
 * 1) Replace publisherId with your own ID from AdSense (Account > Settings > Account information),
 *    e.g. "ca-pub-1234567890123456".
 * 2) Set enabled to true ONLY after your AdSense account has been created.
 * 3) Optional: create "Display ads" units in AdSense and paste each numeric ad-slot ID below.
 *    Leave a slot as "" to skip it. If you only want Auto ads, set autoAds: true and leave slots empty.
 * While enabled is false, NO Google code is loaded and NO empty ad boxes are shown.
 */
window.WHC_ADS = {
  enabled: false,
  publisherId: "ca-pub-XXXXXXXXXXXXXXXX",
  autoAds: false,
  slots: {
    "article-top": "",     // under the article introduction
    "article-middle": "",  // between article sections
    "article-bottom": "",  // after the article, before related articles
    "listing": "",         // between rows on the Knowledge Hub listing
    "sidebar": ""          // article sidebar (desktop)
  }
};
