document.addEventListener('DOMContentLoaded', () =>{
    // highlight current active navigation link
    const currentPath = window.location.pathname;
    document.querySelectorAll('.tcv-navbar .nav-link').forEach(link => {
        if(link.getAttribute('href') === currentPath){
            link.classList.add('active');
        }
    })
})