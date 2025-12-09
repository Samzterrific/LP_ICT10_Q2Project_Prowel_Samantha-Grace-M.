from js import document

clubs = {
    "Robotics": {
        "name": "Robotics Club",
        "description": "Design, build, and program robots for competitions.",
        "time": "Every Tuesday 3:45–5:30 PM",
        "location": "Computer Lab",
        "advisor": "Mr. Jung Wooyoung",
        "members": 26,
        "category": "Academic"
    },
    "Arts": {
        "name": "Arts Club",
        "description": "Painting, sketching, crafts, and art exhibits.",
        "time": "Every Thursday 4:00–5:00 PM",
        "location": "Art Room",
        "advisor": "Mr. Jeong Yunho",
        "members": 26,
        "category": "Creative"
    },
    "Sports": {
        "name": "Sports Club",
        "description": "Physical fitness, sports training, and tournaments.",
        "time": "Every Friday 3:00–5:00 PM",
        "location": "Gym",
        "advisor": "Coach Choi San",
        "members": 26,
        "category": "Athletics"
    },
    "Music": {
        "name": "Music Club",
        "description": "Band practice, instrument lessons, and performances.",
        "time": "Every Monday 4:00–5:30 PM",
        "location": "Music Room",
        "advisor": "Mr. Kim Hongjoong",
        "members": 27,
        "category": "Performing Arts"
    }
}

def show_info(event):
    selected = document.getElementById("club_select").value
    club = clubs[selected]

    info = (
        f"{club['name']}\n"
        f"Description: {club['description']}\n"
        f"Meeting Time: {club['time']}\n"
        f"Location: {club['location']}\n"
        f"Advisor: {club['advisor']}\n"
        f"Number of Members: {club['members']}\n"
        f"Category: {club['category']}"
    )

    box = document.getElementById("club_output")
    box.style.display = "block"
    box.innerText = info