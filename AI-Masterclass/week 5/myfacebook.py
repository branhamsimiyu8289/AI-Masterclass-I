#Step 2: This is what the Graph API returns for facebook.com/Marrione Ke
fb_response = {
    "id": "100084119743969",
    "name": "Marrione Ke",
    "about": "Benovolent| Influencer 2024 | Health",
    "fan_count": 5000,
    "followers_count": 6609,
    "category": "Health",
    "link": "https://www.facebook.com/profile.php?id=100084119743969"
}

# Step 3: Parse it exactly as you have learned
name       = fb_response["name"]
about      = fb_response["about"]
fans       = fb_response["fan_count"]
followers  = fb_response["followers_count"]
page_link  = fb_response["link"]
print("=" * 70)
print("FACEBOOK PAGE DATA")
print("=" * 70)
print(f"\n  Page:       {name}")
print(f"\n  About:      {about}")
print(f"\n  Page likes: {fans:,}")
print(f"\n  Followers:  {followers:,}")
print(f"\n  Link:       {page_link}")
print("=" * 70)


