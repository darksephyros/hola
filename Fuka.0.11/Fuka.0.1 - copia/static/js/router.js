/* ==========================
   ROUTER SIMPLE SPA
   ========================== */


const Router = {


    currentView: "home",



    navigate(view){


        this.currentView = view;


        const app =
            document.getElementById(
                "app"
            );


        if(!app)
            return;



        switch(view){


            case "home":

                app.style.display =
                    "block";

                break;



            case "library":

                app.style.display =
                    "block";

                break;



            case "player":

                app.style.display =
                    "block";

                break;


            default:

                console.warn(
                    "Vista no encontrada:",
                    view
                );

        }


    },



    init(){


        window.addEventListener(
            "popstate",
            () => {

                const path =
                    window.location.hash
                    .replace("#","")
                    || "home";


                this.navigate(
                    path
                );

            }
        );


    }


};

window.Router = Router;
