from pyscript import document

# Dictionary separating players into unique teams
teams_data = {
    "rb": ["Gonzales", "Ramos", "Funtanilla", "Paz", "Tiongson", "Mendoza", "Santos", "Cruz", "San Juan", "De La Cruz", "Bandong"],
    "bb": ["Fabro", "Taguiga", "Datu", "Esguerra", "Francisco", "Ibarra", "Clara", "Reyes", "West", "Lilagan", "Belsa"],
    "gh": ["Mateo", "Smith", "Mallari", "Natividad", "Naldoza", "Escarda", "Deray", "Damaso", "Salvi", "Irene", "Pelaez"],
    "yt": ["Jekyll", "Hyde", "Tiago", "Tan", "Del Prado", "Ferrer", "Ligas", "Mendoza", "Santos", "Ramos", "Francisco"]
}

def display_teammates_py(event):
    # Corrected casing for getElementById
    selection = document.getElementById("team-select").value
    output_div = document.getElementById("output")
    
    # Clear previous list and check if a valid team is selected
    output_div.innerHTML = ""
    if selection not in teams_data:
        output_div.innerHTML = "<p style='text-align: center; color: #999;'>Select a team!</p>"
        return

    # Get the specific list for the selected team
    current_team_players = teams_data[selection]

    # Start the list container
    html_content = "<ul class='list-group'>"

    # Requirement: Display names using Python Loops
    for person in current_team_players:
        # This loop generates a unique card/item for every person in that specific team
        html_content += f"""
        <li class='list-group-item' style='border-left: 10px solid var(--team-blue);'>
            👤 {person}
        </li>
        """
    
    html_content += "</ul>"
    
    # Inject the looped content into the HTML
    output_div.innerHTML = html_content