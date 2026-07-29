document.addEventListener("DOMContentLoaded", function () {

    // ==========================
    // LIKE
    // ==========================

    document.querySelectorAll(".like-btn").forEach(button => {

        button.addEventListener("click", function () {

            let postId = this.dataset.id;

            fetch(`/interacao/like/${postId}/`, {

                method: 'POST',

                headers: {
                    'X-CSRFToken': getCookie('csrftoken'),
                    'X-Requested-With': "XMLHttpRequest"
                }

            })

            .then(response => response.json())

            .then(data => {

                if (data.liked){

                    this.classList.add("liked");

                    this.innerHTML="❤️ Gostei";

                }else{

                    this.classList.remove("liked");

                    this.innerHTML="👍 Gosto";

                }

            });

        });

    });

});


//===========================
// CSRF
//===========================

function getCookie(name){

    let cookieValue=null;

    if(document.cookie && document.cookie!==""){

        let cookies=document.cookie.split(";");

        for(let i=0;i<cookies.length;i++){

            let cookie=cookies[i].trim();

            if(cookie.substring(0,name.length+1)===name+"="){

                cookieValue=decodeURIComponent(cookie.substring(name.length+1));

                break;

            }

        }

    }

    return cookieValue;

}