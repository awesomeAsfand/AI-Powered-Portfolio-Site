// main/static/main/js/main.js
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        document.querySelector(this.getAttribute('href')).scrollIntoView({
            behavior: 'smooth'
        });
    });
});


document.body.addEventListener('htmx:afterRequest', function(evt) {
    if (evt.target.tagName === 'FORM' && evt.detail.successful) {
        evt.target.reset();
    }
});


