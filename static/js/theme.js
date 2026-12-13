// Light and dark mode switch. The choice is remembered on this device.
// Until someone picks, the site follows the device's own light or dark setting.
(function () {
    var root = document.documentElement;

    function current() { return root.getAttribute('data-theme') === 'dark' ? 'dark' : 'light'; }

    function label() {
        var dark = current() === 'dark';
        document.querySelectorAll('[data-theme-toggle]').forEach(function (btn) {
            btn.setAttribute('aria-pressed', dark ? 'true' : 'false');
            btn.setAttribute('title', dark ? 'Switch to light mode' : 'Switch to dark mode');
        });
    }

    function set(theme, remember) {
        root.classList.add('theme-fade');
        root.setAttribute('data-theme', theme);
        if (remember) { try { localStorage.setItem('theme', theme); } catch (e) {} }
        label();
        window.setTimeout(function () { root.classList.remove('theme-fade'); }, 350);
    }

    document.addEventListener('click', function (e) {
        var btn = e.target.closest('[data-theme-toggle]');
        if (btn) { set(current() === 'dark' ? 'light' : 'dark', true); }
    });

    // Follow the device setting while the person has not chosen one themselves
    if (window.matchMedia) {
        var mq = window.matchMedia('(prefers-color-scheme: dark)');
        var follow = function (ev) {
            var saved = null;
            try { saved = localStorage.getItem('theme'); } catch (e) {}
            if (saved !== 'dark' && saved !== 'light') { set(ev.matches ? 'dark' : 'light', false); }
        };
        if (mq.addEventListener) { mq.addEventListener('change', follow); } else if (mq.addListener) { mq.addListener(follow); }
    }

    label();
})();
