document.addEventListener("DOMContentLoaded", function () {

    const likeButtons =
        document.querySelectorAll(".like-btn");


    likeButtons.forEach(function (button) {

        button.addEventListener("click", function () {

            const postId = this.dataset.postId;
            const gostou= likeButtons.classList.contains("bi-hand-thumbs-up-fill");


            fetch(
                `/interactions/like/${postId}/`,
                {
                    method: "POST",

                    headers: {
                        "X-CSRFToken":
                            getCookie("csrftoken"),

                        "X-Requested-With":
                            "XMLHttpRequest"
                    }
                }
            )

                .then(response => {

                    if (!response.ok) {

                        throw new Error(
                            "Erro ao processar o like."
                        );

                    }

                    return response.json();

                })

                .then(data => {

                    const counter =
                        document.getElementById(
                            `likes-count-${postId}`
                        );


                    if (counter) {

                        counter.textContent =
                            data.total_likes;

                    }


                    if (data.liked) {

                        button.classList.add("liked");

                    } else {

                        button.classList.remove("liked");

                    }

                })

                .catch(error => {

                    console.error(error);

                });

        });

    });

});


function getCookie(name) {

    let cookieValue = null;


    if (document.cookie &&
        document.cookie !== "") {

        const cookies =
            document.cookie.split(";");


        for (let cookie of cookies) {

            cookie = cookie.trim();


            if (
                cookie.substring(
                    0,
                    name.length + 1
                ) === name + "="
            ) {

                cookieValue =
                    decodeURIComponent(
                        cookie.substring(
                            name.length + 1
                        )
                    );

                break;

            }

        }

    }


    return cookieValue;

}
//==========comentario =======//

const comentarioButtons =
    document.querySelectorAll(".comentario-btn");


comentarioButtons.forEach(function (button) {

    button.addEventListener("click", function () {

        const postId =
            this.dataset.postId;

        const input =
            document.querySelector(
                `.comentario-input[data-post-id="${postId}"]`
            );

        const texto =
            input.value.trim();


        if (!texto) {
            return;
        }


        fetch(
            `/interactions/comentario/${postId}/`,
            {

                method: "POST",

                headers: {

                    "X-CSRFToken":
                        getCookie("csrftoken"),

                    "X-Requested-With":
                        "XMLHttpRequest",

                    "Content-Type":
                        "application/x-www-form-urlencoded"

                },

                body:
                    `texto=${encodeURIComponent(texto)}`

            }
        )

            .then(response => {

                if (!response.ok) {

                    throw new Error(
                        "Erro ao adicionar comentário."
                    );

                }

                return response.json();

            })

            .then(data => {

                const comentarioList =
                    document.getElementById(
                        `comentario-${postId}`
                    );


                comentarioList.insertAdjacentHTML(
                    "beforeend",
                    data.html
                );


                input.value = "";


                const counter =
                    document.querySelector(
                        `.comentario-count[data-post-id="${postId}"]`
                    );


                if (counter) {

                    counter.textContent =
                        data.total_comentario;

                }

            })

            .catch(error => {

                console.error(error);

            });

    });

});


function togglePostMenu(posId) {
    const menu = document.getElementById(
        `post-menu-${postId}`
    );
    document.querySelectorAll(".post-menu-dropdown").forEach(item => {
        if (item !== menu) {
            item.classList.remove("show");
        }
    });
    menu.classList.toggle("show");
}
document.addEventListener("click", function (event) {
    if (!event.target.closest(".post-menu")
    ) {
        document.querySelectorAll(".post-menu-dropdown").forEach(menu => {
            menu.classList.remove("show");
        });
    }

});