$(document).ready(function() {

    $('.text').textillate({
        loop: true,
        sync: true,
        in: {
            effect: "bounceIn",
        },
        out: {
            effect: "bounceOut",
        },
    });


    //siri configration
    var siriWave = new SiriWave({
        container: document.getElementById("siri-container"),
        width: 800,
        height: 200,
        style: "ios9",
        amplitud: "1",
        speed: "0.30",
        autostart: true,
    });
    // siri message animation
    $('.siri-message').textillate({
        loop: true,
        sync: true,
        in: {
            effect: "bounceIn",
        },
        out: {
            effect: "bounceOut",

        },
    });

    // mic button 
    $("#micbtn").click(function() {
        eel.play_assistant_sound()
        $("#Ovel").attr("hidden", true)
        $("#SiriWave").attr("hidden", false)
        eel.takeallCommands()()
    });

});