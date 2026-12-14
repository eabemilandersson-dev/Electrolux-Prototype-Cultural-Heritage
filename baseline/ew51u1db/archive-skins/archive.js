/* Archive Skins – förslag. Utförandeväljaren byter bild, namn och pris. Inget köp görs. */
(function(){
  var V={
    lux:{name:'Archive Skin · Luxmetoden 1926',img:'img/poster-luxmetoden.jpg',price:'2 615 SEK',poster:true},
    nothing:{name:'Archive Skin · Nothing sucks like Electrolux',img:'img/poster-nothing-sucks.jpg',price:'2 615 SEK',poster:true},
    original:{name:'Standard · Light Denim Blue',img:'../assets/img/250718IZZQ-tif-8b3ffb28.avif',price:'2 316 SEK',poster:false}
  };
  var main=document.querySelector('.product-landing__top .swiper-slide img');
  // Priset står både i köprutan och i den fasta raden; paketerbjudandets priser lämnas orörda
  var prices=[].filter.call(document.querySelectorAll('[data-webid="final-price"]'),function(e){return !e.closest('.soft-bundles') && /^2\s316 SEK/.test(e.textContent.trim());});
  var label=document.getElementById('ax-picked');
  var slide=main && main.closest('.swiper');
  // Rabattmärket flyttas från bildens hörn till priset i köprutan, där besparingen hör hemma
  var tag=document.querySelector('.product-landing__left .image-gallery-product__tag-label');
  var box=prices[0] && prices[0].closest('[data-webid="price-container"]');
  if(tag && box){ tag.classList.add('ax-save'); box.parentNode.insertBefore(tag, box.nextSibling); }
  function pick(k,btn){
    var v=V[k]; if(!v) return;
    if(main){ main.src=v.img; main.removeAttribute('srcset'); main.classList.toggle('ax-poster',v.poster); main.alt=v.name; }
    if(slide) slide.classList.toggle('ax-tall',v.poster);
    prices.forEach(function(e){e.textContent=v.price;});
    if(label) label.textContent=v.name;
    document.querySelectorAll('.ax-swatch').forEach(function(b){b.setAttribute('aria-checked',b===btn?'true':'false');});
  }
  document.querySelectorAll('.ax-swatch').forEach(function(b){ b.addEventListener('click',function(){pick(b.dataset.v,b);}); });
  var start=document.querySelector('.ax-swatch[data-v="lux"]'); if(start) pick('lux',start);
  document.querySelectorAll('[data-ax-buy]').forEach(function(b){ b.addEventListener('click',function(e){ e.preventDefault(); var t=b.parentNode.querySelector('.ax-toast'); if(t) t.textContent='Prototype: nothing is bought.'; }); });
})();
