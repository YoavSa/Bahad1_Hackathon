const params = new URLSearchParams(window.location.search); // current query params
const coursesBtn = document.getElementById("coursesBtn");
const personalBtn = document.getElementById("personalBtn");
const usersBtn = document.getElementById("usersBtn");
const uploadBtn = document.getElementById("uploadBtn");
const homeBtn = document.getElementById("homeBtn");

if (homeBtn)
    homeBtn.href = "/page/home?" + params.toString();
if (coursesBtn)
    coursesBtn.href = "/page/courses?" + params.toString();
if (personalBtn)
    personalBtn.href = "/page/personal?" + params.toString();
if (usersBtn)
    usersBtn.href = "/page/users?" + params.toString();
if (uploadBtn)
    uploadBtn.href = "/page/upload?" + params.toString();