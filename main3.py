from pyscript import document

def check_eligibility_py(event):
    # Get the inputs
    res_reg = document.querySelector('input[name="register"]:checked')
    res_med = document.querySelector('input[name="medical"]:checked')
    section = document.querySelector("#section").value
    
    # Get the output elements
    result_div = document.querySelector("#result")
    img_element = document.querySelector("#teamImage")

    # 1. Validation check
    if not res_reg or not res_med or not section:
        result_div.style.color = "#ff8a80"
        result_div.innerHTML = "Please answer everything! ✨"
        img_element.style.display = "none"
        return

    # 2. Eligibility Requirements check
    if res_reg.value == "no" or res_med.value == "no":
        result_div.style.color = "#ff8a80"
        result_div.innerHTML = "Not eligible yet! Please register and get medical clearance. ❌"
        img_element.style.display = "none"
        return

    # 3. Assign Team Images and Text
    if section == "Ruby":
        img_element.src = "https://mir-s3-cdn-cf.behance.net/project_modules/1400/b3130029774351.56bd3643cee94.png" 
        result_div.style.color = "#ff8a80"
        result_div.innerHTML = "Welcome to RED BULLDOGS! ❤️"
        
    elif section == "Emerald":
        # Green Hornets image link
        img_element.src = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQkmjt5GmY_69eYqBOQcNKR-bZMjHGhuC7JHg&s"
        result_div.style.color = "#2d6a4f"
        result_div.innerHTML = "Welcome to GREEN HORNETS! 🌿"
        
    elif section == "Sapphire":
        img_element.src = "https://static.vecteezy.com/system/resources/previews/049/427/435/non_2x/bold-blue-bear-logo-in-a-geometric-style-free-vector.jpg"
        result_div.style.color = "#80d8ff"
        result_div.innerHTML = "Welcome to BLUE BEARS! 🌊"
        
    elif section == "Jade":
        img_element.src = "https://static.vecteezy.com/system/resources/previews/049/426/238/non_2x/a-fierce-yellow-tiger-mascot-with-a-snarling-expression-perfect-for-sport-teams-school-logos-or-any-brand-that-needs-a-powerful-and-authoritative-image-free-vector.jpg"
        result_div.style.color = "#d4af37"
        result_div.innerHTML = "Welcome to YELLOW TIGERS! ☀️"

    # Show the image once set
    img_element.style.display = "block"