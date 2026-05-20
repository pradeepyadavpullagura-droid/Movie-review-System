from datetime import datetime

movies = {}
users = {}
history = []

def add_movie():
    name = input("Movie name: ").strip()
    genres_input = input("Genres (comma-separated): ").strip()
    genres = {g.strip().lower() for g in genres_input.split(",")}
    movies[name] = {"genres": genres, "watched": False}
    print(f"Added '{name}' with genres: {genres}")

def add_user():
    name = input("Username: ").strip()
    prefs_input = input("Preferred genres (comma-separated): ").strip()
    prefs = {g.strip().lower() for g in prefs_input.split(",")}
    users[name] = {"pref_genres": prefs}
    print(f"User '{name}' added with preferences: {prefs}")

def recommend():
    username = input("Username: ").strip()
    if username not in users:
        print("User not found!")
        return
    user_prefs = users[username]["pref_genres"]
    print(f"\nRecommendations for {username}:")
    found = False
    for movie, data in movies.items():
        if not data["watched"]:
            matches = user_prefs.intersection(data["genres"])
            if matches:
                print(f"- {movie} (matching genres: {matches})")
                found = True
    if not found:
        print("No recommendations found.")

def watch_movie():
    username = input("Username: ").strip()
    movie_name = input("Movie name: ").strip()
    if username not in users:
        print("User not found!")
        return
    if movie_name not in movies:
        print("Movie not found!")
        return
    movies[movie_name]["watched"] = True
    history.append({"user": username, "movie": movie_name, "date": datetime.now().strftime("%Y-%m-%d")})
    print(f"{username} watched '{movie_name}'")

def save_data():
    with open("data.txt", "w") as f:
        f.write("MOVIES\n")
        for name, data in movies.items():
            f.write(f"{name}|{','.join(data['genres'])}|{data['watched']}\n")
        f.write("USERS\n")
        for name, data in users.items():
            f.write(f"{name}|{','.join(data['pref_genres'])}\n")
        f.write("HISTORY\n")
        for entry in history:
            f.write(f"{entry['user']}|{entry['movie']}|{entry['date']}\n")
    print("Data saved to data.txt")

def load_data():
    global movies, users, history
    try:
        with open("data.txt", "r") as f:
            section = None
            for line in f:
                line = line.strip()
                if line == "MOVIES":
                    section = "movies"
                elif line == "USERS":
                    section = "users"
                elif line == "HISTORY":
                    section = "history"
                elif line and section == "movies":
                    parts = line.split("|")
                    movies[parts[0]] = {"genres": set(parts[1].split(",")), "watched": parts[2] == "True"}
                elif line and section == "users":
                    parts = line.split("|")
                    users[parts[0]] = {"pref_genres": set(parts[1].split(","))}
                elif line and section == "history":
                    parts = line.split("|")
                    history.append({"user": parts[0], "movie": parts[1], "date": parts[2]})
        print("Data loaded from data.txt")
    except FileNotFoundError:
        print("No saved data found.")

while True:
    print("\n=== Movie Recommendation System ===")
    print("1. Add Movie | 2. Add User | 3. Recommend | 4. Watch Movie | 5. Save | 6. Load | 0. Quit")
    choice = input("Choose: ").strip()
    if choice == "1":
        add_movie()
    elif choice == "2":
        add_user()
    elif choice == "3":
        recommend()
    elif choice == "4":
        watch_movie()
    elif choice == "5":
        save_data()
    elif choice == "6":
        load_data()
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")