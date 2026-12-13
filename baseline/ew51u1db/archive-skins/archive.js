/* Archive Skins – förslag. Utförandeväljaren byter bild, namn och pris. Inget köp görs. */
(function(){
  var V={
    original:{name:'Original · Light Denim Blue',img:'../assets/img/250718IZZQ-tif-8b3ffb28.avif',price:'2 316 SEK'},
    lux:{name:'Archive Skin · Luxmetoden 1926',img:'img/render-lux.webp',price:'2 615 SEK'},
    mobile:{name:'Archive Skin · Vacuum Mobile',img:'img/render-mobile.webp',price:'2 615 SEK'},
    creaz:{name:'Archive Skin · Le ultime creazioni',img:'img/render-creaz.webp',price:'2 615 SEK'}
  };
  var main=document.querySelector('.product-landing__top .swiper-slide-active img, .product-landing__top .swiper-slide img');
  // Priset står både i köprutan och i den fasta raden; paketerbjudandets priser lämnas orörda
  var prices=[].filter.call(document.querySelectorAll('[data-webid="final-price"]'),function(e){return !e.closest('.soft-bundles') && /^2\s316 SEK/.test(e.textContent.trim());});
  var label=document.getElementById('ax-picked');
  function pick(k,btn){
    var v=V[k]; if(!v) return;
    if(main){ main.src=v.img; main.removeAttribute('srcset'); }
    prices.forEach(function(e){e.textContent=v.price;});
    if(label) label.textContent=v.name;
    document.querySelectorAll('.ax-swatch').forEach(function(b){b.setAttribute('aria-checked',b===btn?'true':'false');});
  }
  document.querySelectorAll('.ax-swatch').forEach(function(b){ b.addEventListener('click',function(){pick(b.dataset.v,b);}); });
  var start=document.querySelector('.ax-swatch[data-v="lux"]'); if(start) pick('lux',start);
  document.querySelectorAll('[data-ax-buy]').forEach(function(b){ b.addEventListener('click',function(e){ e.preventDefault(); var t=b.parentNode.querySelector('.ax-toast'); if(t) t.textContent='Prototyp: inget köp görs.'; }); });
})();
