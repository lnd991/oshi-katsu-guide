(function () {
  var PAGE_SIZE = 9;
  document.querySelectorAll('.cards[data-page-size]').forEach(function (grid) {
    var key = grid.getAttribute('data-key');
    var cards = Array.prototype.slice.call(grid.children).filter(function (el) {
      return el.classList.contains('card');
    });
    if (cards.length <= PAGE_SIZE) return;
    var moreWrap = document.querySelector('[data-more-for="' + key + '"]');
    if (!moreWrap) return;
    var btn = moreWrap.querySelector('.more-btn');
    var count = moreWrap.querySelector('.more-count');
    var shown = PAGE_SIZE;

    function apply() {
      cards.forEach(function (card, i) {
        card.style.display = i < shown ? '' : 'none';
      });
      var rest = cards.length - shown;
      moreWrap.hidden = rest <= 0;
      if (count) count.textContent = '（残り ' + rest + ' 件）';
    }
    btn.addEventListener('click', function () {
      shown = Math.min(shown + PAGE_SIZE, cards.length);
      apply();
    });
    apply();
  });
})();
