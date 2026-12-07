    const header = document.querySelector('header');

    window.addEventListener('scroll', function(){
        header.classList.toggle('sticky', window.scrollY > 60);
        
    });
    const imagenes=[
        'img/aut.jpg',
        'img/sol.jpg',
        'img/star.jpg'
    ]
    const heroSection = document.querySelector('.hero');
    const intervalo = 5000;
    let indiceImagen =0;

    function cambiarImagen() {
        heroSection.style.backgroundImage = `linear-gradient(to left,
            rgba(137,41,73,0.6),
            rgba(67,106,172,0.6),
            rgba(67,183,184,0.6)), url(${imagenes[indiceImagen]})`;
        indiceImagen = (indiceImagen + 1) % imagenes.length;
    }

    setInterval(cambiarImagen, intervalo);

    //muestra el menu en dispositivos moviles en pantallas pequeñas
    let menu = document.querySelector('#menu-icon');
    let navbar = document.querySelector('.menu');
    let enlaces= document.querySelectorAll('.menu a');
    menu.onclick = () => {
        navbar.classList.toggle('open');
        menu.classList.toggle('bx-x');
    }

    enlaces.forEach(link => {
    link.onclick = () => {
        navbar.classList.remove('open');
        menu.classList.remove('bx-x');
    };
    });

    // ===== VALIDACIÓN DEL FORMULARIO DE CONTACTO =====
    const formulario = document.getElementById("formContacto");
    const resultado = document.getElementById("resultado");

    // Revisa que el correo tenga formato texto@dominio.ext
    function correoValido(correo) {
        const patron = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return patron.test(correo);
    }

    function mostrarError(texto) {
        resultado.textContent = texto;
        resultado.style.color = "red";
    }

    formulario.addEventListener("submit", function (evento) {
        // Evita que la página se recargue al pulsar "Enviar"
        evento.preventDefault();

        const nombre = document.getElementById("nombre").value.trim();
        const correo = document.getElementById("correo").value.trim();
        const mensaje = document.getElementById("mensaje").value.trim();

        if (nombre === "") {
            mostrarError("Por favor, escribe tu nombre.");
        } else if (!correoValido(correo)) {
            mostrarError("Ingresa un correo electrónico válido.");
        } else if (mensaje === "") {
            mostrarError("Por favor, escribe un mensaje.");
        } else {
            resultado.textContent = "¡Mensaje enviado correctamente!";
            resultado.style.color = "green";
            formulario.reset();
        }
    });

    var typed = new Typed('#typed',{
        strings: ['<i> los autos mas perrones aqui<i>',
            'modelos de alta gama',
        'somos la mejor opcion',
        'tu comodidad es nuestro compromiso'
    ],
    typeSpeed: 50,
    backSpeed: 50,
    loop: "true",
    cursorChar: ""
    })
    const swiper = new Swiper('.swiper', {
    // Optional parameters
    direction: 'horizontal',
    loop: true,

    // If we need pagination
    pagination: {
        el: '.swiper-pagination',
    },

    // Navigation arrows
    navigation: {
        nextEl: '.swiper-button-next',
        prevEl: '.swiper-button-prev',
    },

    // And if we need scrollbar
    scrollbar: {
        el: '.swiper-scrollbar',
    },
    });