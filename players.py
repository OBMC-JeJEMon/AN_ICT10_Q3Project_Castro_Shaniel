from pyscript import document

def show(event):
    classmates = [
        "Ayson, Kevin", "Basilio, Briella", "Basilio, Lex", "Becker, Yhana", "Buñag, Euwen", "Capati, Mathew", "Castro, Shaniel",
        "Chua, Jean", "Crisostomo, Anthony", "David, Venice", "Dizon, Sam", "Dumandan, Michael", 
        "Ferrer, Samantha", "Galang, Gabriel", "Garcia, Alexandria", "Gorospe, Kristen", "Joson, Mischa", 
        "Marcelo, Charina", "Manaloto, Zia", "Muyrong, Anela", "Pangilinan, Eizack", "Panlaqui, Marcus", "Pare, Azeya", "Ponio, Michael", 
        "Sunga, Qwinzy", "Sze, Daniel", "Wijangco, Mertina", "Yabut, Tristan"
    ]
    
    list_element = document.querySelector("#player")
    
    list_element.innerHTML = ""
    
    for name in classmates:
        li = document.createElement("li")
        li.innerText = name
        list_element.appendChild(li)