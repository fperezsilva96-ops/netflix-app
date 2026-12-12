from google.cloud import firestore

# Lee la llave descargada de Firebase
db = firestore.Client.from_service_account_json("serviceAccountKey.json")

MOVIES = [
    ("Say Anything...", "Comedy", "Cameron Crowe", "Gracie Films"),
    ("Cop", "Crime", "James B. Harris", "Atlantic Entertainment Group"),
    ("Like Father Like Son", "Comedy", "Rod Daniel", "Imagine Films Entertainment"),
    ("Out of Bounds", "Action", "Richard Tuggle", "Columbia Pictures Corporation"),
    ("Mama, There's a Man in Your Bed", "Comedy", "Coline Serreau", "Cinéa"),
    ("Indiana Jones and the Last Crusade", "Action", "Steven Spielberg", "Paramount Pictures"),
    ("Mr. North", "Comedy", "Danny Huston", "Heritage Entertainment Inc."),
    ("UHF", "Comedy", "Jay Levey", "Cinecorp SAC"),
    ("Weekend at Bernie's", "Adventure", "Ted Kotcheff", "Gladden Entertainment"),
    ("Graveyard Shift", "Horror", "Ralph S. Singleton", "Paramount Pictures"),
    ("Who's That Girl", "Comedy", "James Foley", "Guber-Peters Company"),
    ("Empire of the Sun", "Drama", "Steven Spielberg", "Amblin Entertainment"),
    ("Always", "Fantasy", "Steven Spielberg", "Universal Pictures"),
    ("Dream Lover", "Crime", "Alan J. Pakula", "Metro-Goldwyn-Mayer (MGM)"),
    ("Crazy Love", "Drama", "Dominique Deruddere", "Centre du Cinéma"),
    ("My Demon Lover", "Comedy", "Charlie Loventhal", "New Line Cinema"),
    ("Sea of Love", "Crime", "Harold Becker", "Universal Pictures"),
    ("I Love You to Death", "Comedy", "Lawrence Kasdan", "Chestnut Hill Productions"),
    ("A Man in Love", "Drama", "Diane Kurys", "Alexandre Films"),
    ("Can't Buy Me Love", "Comedy", "Steve Rash", "Apollo Pictures"),
    ("Big", "Comedy", "Penny Marshall", "Twentieth Century Fox"),
    ("Titanic", "Drama", "James Cameron", "Warner Bros."),
]

collection = db.collection("movies")
for name, genre, director, company in MOVIES:
    # .add() crea un documento con ID automático
    collection.add(
        {"name": name, "genre": genre, "director": director, "company": company}
    )

print(f"Se insertaron {len(MOVIES)} películas.")