const params = new URLSearchParams(window.location.search); // current query params
const homeBtn = document.getElementById("homeBtn");

if (homeBtn)
    homeBtn.href = "/page/home?" + params.toString();