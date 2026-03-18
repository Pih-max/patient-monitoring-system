function startMonitoring() {
    fetch("http://127.0.0.1:5000/start")
    .then(res => res.json())
    .then(data => alert(data.message));
}

function uploadVideo() {
    let file = document.getElementById("file").files[0];

    let formData = new FormData();
    formData.append("file", file);

    fetch("http://127.0.0.1:5000/video", {
        method: "POST",
        body: formData
    })
    .then(res => res.json())
    .then(data => alert(data.message));
}

function getReport() {
    fetch("http://127.0.0.1:5000/report")
    .then(res => res.json())
    .then(data => {
        console.log(data);
        alert("Report Loaded (Check Console)");
    });
}