function openTab(evt, tabName){
    const contents = document.getElementsByClassName("tab-content");
    for(let i=0;i<contents.length;i++){
        contents[i].classList.remove("active");
    }
    const buttons = document.getElementsByClassName("tab-btn");
    for(let i=0;i<buttons.length;i++){
        buttons[i].classList.remove("active");
    }
    document.getElementById(tabName).classList.add("active");
    evt.currentTarget.classList.add("active");
}
