
import csv
import random
from datetime import datetime, timedelta

random.seed(42)

platforms = ["Instagram", "LinkedIn", "X"]
post_types = ["Image", "Video", "Carousel", "Text"]

captions = [
    "Discover something new today! #Innovation #Growth",
    "What do you think about this idea? Share your thoughts! #Community",
    "Small steps lead to big achievements. #Motivation #Success",
    "Here are 5 tips to improve your skills! #Learning #Tips",
    "Behind every success is consistent effort. #Inspiration",
    "Let's explore new opportunities together! #Future #Ideas",
    "Your journey starts with one step. #GrowthMindset",
    "Technology is changing the world. What is your opinion? #Technology",
    "Learn, grow and achieve more every day! #Learning",
    "Creating better experiences through innovation. #Business"
]

start_date = datetime(2026, 1, 1)

with open("data/social_posts.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "post_id", "platform", "post_type", "posted_at",
        "caption", "likes", "comments", "shares"
    ])

    for i in range(1, 151):
        platform = random.choice(platforms)
        post_type = random.choice(post_types)

        date = start_date + timedelta(days=random.randint(0, 300))
        hour = random.choice([8, 9, 10, 12, 13, 17, 18, 19, 20, 21])
        posted_at = date.replace(hour=hour, minute=0)

        caption = random.choice(captions)

        # Generate synthetic engagement values
        likes = random.randint(20, 1500)
        comments = random.randint(0, 200)
        shares = random.randint(0, 150)

        writer.writerow([
            f"P{i:03d}",
            platform,
            post_type,
            posted_at.strftime("%Y-%m-%d %H:%M:%S"),
            caption,
            likes,
            comments,
            shares
        ])

print("Dataset created successfully!")
print("Total posts: 150")
print("File: data/social_posts.csv")
