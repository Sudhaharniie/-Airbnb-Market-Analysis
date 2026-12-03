import pandas as pd

# Load dataset
df = pd.read_csv("dataset/Airbnb_Master_Dataset.csv")

print("Dataset loaded successfully!")

print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns)

print("\nDataset information:")
df.info()
print("Full dataset:", df.shape)
print("First five rows:", df.head().shape)
# Check missing values in each column

print(df.isnull().sum())

missing_values = df.isnull().sum()

print(missing_values.sort_values(ascending=False))

# Check duplicate rows
duplicates = df.duplicated().sum()

print("Total Duplicate Rows:", duplicates)

duplicate_ids = df["Airbnb_ListingID"].duplicated().sum()

print("Duplicate Listing IDs:", duplicate_ids)

print("Bathrooms Median:", df["Bathrooms"].median())
print("Bedrooms Median:", df["Bedrooms"].median())
print("Beds Median:", df["Beds"].median())
print("Host Experience Median:", df["Host_ExperienceYears"].median())

# Handle missing numerical values

df["Bathrooms"] = df["Bathrooms"].fillna(df["Bathrooms"].median())

df["Bedrooms"] = df["Bedrooms"].fillna(df["Bedrooms"].median())

df["Beds"] = df["Beds"].fillna(df["Beds"].median())

df["Host_ExperienceYears"] = df["Host_ExperienceYears"].fillna(
    df["Host_ExperienceYears"].median()
)

print("Missing numerical values handled successfully!")

print("\nRemaining Missing Values:")
print(df[["Bathrooms", "Bedrooms", "Beds", "Host_ExperienceYears"]].isnull().sum())

# Handle missing categorical values

df["Host_FirstName"] = df["Host_FirstName"].fillna("Unknown")

df["Road"] = df["Road"].fillna("Not Available")

df["Neighbourhood"] = df["Neighbourhood"].fillna("Not Available")

df["AddressCity"] = df["AddressCity"].fillna("Not Available")

df["GuestFavourite_Tier"] = df["GuestFavourite_Tier"].fillna("No Tier")

df["Host_LanguagesSpoken"] = df["Host_LanguagesSpoken"].fillna("Not Available")

print("Categorical missing values handled successfully!")

print("\nRemaining Missing Values:")
print(df[[
    "Host_FirstName",
    "Road",
    "Neighbourhood",
    "AddressCity",
    "GuestFavourite_Tier",
    "Host_LanguagesSpoken"
]].isnull().sum())

# Convert date columns into datetime format

date_columns = [
    "Scrape_Date",
    "FirstAvailable_Date",
    "LastAvailable_Date",
    "RecordInserted"
]

for column in date_columns:
    df[column] = pd.to_datetime(df[column], errors="coerce")

print("Date columns converted successfully!")

print("\nUpdated Data Types:")
print(df[date_columns].dtypes)

# Check missing values in date columns

date_columns = [
    "Scrape_Date",
    "FirstAvailable_Date",
    "LastAvailable_Date",
    "RecordInserted"
]

print("\nMissing values in date columns:")
print(df[date_columns].isnull().sum())

# Check all remaining missing values

print("\nRemaining Missing Values:")
print(df.isnull().sum()[df.isnull().sum() > 0])

# Investigate missing review statistics

print("\nReview Count Analysis:")
print("Total listings:", len(df))
print("Listings with zero reviews:", (df["ReviewCount"] == 0).sum())
print("Listings with reviews:", (df["ReviewCount"] > 0).sum())

# Check review statistics for listings with zero reviews

missing_reviews = df["ReviewLength_AvgWords"].isnull()

print("\nReview Statistics Investigation:")
print(
    "Listings with missing review statistics and zero reviews:",
    ((df["ReviewCount"] == 0) & missing_reviews).sum()
)

print(
    "Listings with missing review statistics but existing reviews:",
    ((df["ReviewCount"] > 0) & missing_reviews).sum()
)

# Fill missing review statistics for listings with zero reviews

review_columns = [
    "ReviewLength_AvgChars",
    "ReviewLength_AvgWords",
    "ReviewPct_MentionedHost",
    "Host_ReplyPct_Reviews"
]

for column in review_columns:
    df.loc[df["ReviewCount"] == 0, column] = (
        df.loc[df["ReviewCount"] == 0, column].fillna(0)
    )

print("\nRemaining missing review statistics:")
print(df[review_columns].isnull().sum())

# Investigate listings with reviews but missing review statistics

missing_review_stats = df["ReviewLength_AvgWords"].isnull()

print("\nReview Count for Listings with Missing Statistics:")
print(df.loc[missing_review_stats, "ReviewCount"].describe())

# Investigate missing host information

print("\nHost Information Investigation:")

print(
    "Missing Host_LanguagesCount:",
    df["Host_LanguagesCount"].isnull().sum()
)

print(
    "Missing Host_VerifiedSince_Year:",
    df["Host_VerifiedSince_Year"].isnull().sum()
)

print(
    "\nMissing both host details:",
    (
        df["Host_LanguagesCount"].isnull()
        & df["Host_VerifiedSince_Year"].isnull()
    ).sum()
)

# Investigate other host details for the same 113 listings

missing_host = df["Host_LanguagesCount"].isnull()

host_columns = [
    "Host_FirstName",
    "Host_ExperienceYears",
    "Host_LanguagesCount",
    "Host_LanguagesSpoken",
    "Host_VerifiedSince_Year",
    "Host_isSuperhost"
]

print("\nOther Missing Host Details:")
print(df.loc[missing_host, host_columns].isnull().sum())

# Handle missing host information

df["Host_LanguagesCount"] = df["Host_LanguagesCount"].fillna(-1)

df["Host_VerifiedSince_Year"] = (
    df["Host_VerifiedSince_Year"].fillna(-1)
)

print("\nRemaining Missing Host Values:")
print(
    df[["Host_LanguagesCount", "Host_VerifiedSince_Year"]]
    .isnull()
    .sum()
)

# Final missing value check

print("\nFinal Missing Values:")
print(df.isnull().sum()[df.isnull().sum() > 0])

print("\nTotal Missing Values:", df.isnull().sum().sum())

# Final dataset shape

print("\nFinal Dataset Shape:")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# Identify price-related columns

print("\nPrice-related Columns:")

for column in df.columns:
    if "price" in column.lower():
        print(column)

        # Display all dataset columns

print("\nAll Dataset Columns:")

for column in df.columns:
    print(column)

    # Room Type Analysis

print("\nRoom Type Distribution:")

print(df["RoomType"].value_counts())

print("\nRoom Type Percentages:")

print(
    df["RoomType"].value_counts(normalize=True) * 100
)

import matplotlib.pyplot as plt

# Room Type Pie Chart

room_counts = df["RoomType"].value_counts()

plt.figure(figsize=(8, 6))

plt.pie(
    room_counts,
    labels=room_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Airbnb Room Type Distribution in Mumbai")

plt.show()


import matplotlib.pyplot as plt

# =====================================
# ROOM TYPE ANALYSIS AND VISUALIZATION
# =====================================

# Count listings by room type
room_counts = df["RoomType"].value_counts()

# Display room type distribution
print("\nRoom Type Distribution:")
print(room_counts)

print("\nRoom Type Percentages:")
print(df["RoomType"].value_counts(normalize=True) * 100)


# =====================================
# 1. PIE CHART
# =====================================

plt.figure(figsize=(8, 6))

plt.pie(
    room_counts,
    labels=room_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Airbnb Room Type Distribution in Mumbai")

plt.savefig("room_type_pie_chart.png", dpi=300, bbox_inches="tight")
plt.show()


# =====================================
# 2. BAR CHART
# =====================================

plt.figure(figsize=(8, 5))

plt.bar(
    room_counts.index,
    room_counts.values
)

plt.title("Number of Airbnb Listings by Room Type in Mumbai")
plt.xlabel("Room Type")
plt.ylabel("Number of Listings")

plt.savefig("room_type_bar_chart.png", dpi=300, bbox_inches="tight")
plt.show()

print("\nRoom type analysis and visualizations completed!")


# =====================================
# NEIGHBOURHOOD ANALYSIS
# =====================================

# Remove listings with unavailable neighbourhood information
neighbourhood_data = df[
    df["Neighbourhood"] != "Not Available"
]

# Count listings in each neighbourhood
neighbourhood_counts = (
    neighbourhood_data["Neighbourhood"].value_counts()
)

# Select the top 10 neighbourhoods
top_10_neighbourhoods = neighbourhood_counts.head(10)

# Display results
print("\nTop 10 Neighbourhoods in Mumbai:")
print(top_10_neighbourhoods)

# Display percentages
print("\nNeighbourhood Percentages:")
print(
    (top_10_neighbourhoods / len(neighbourhood_data)) * 100
)

# =====================================
# NEIGHBOURHOOD BAR CHART
# =====================================

plt.figure(figsize=(11, 6))

plt.barh(
    top_10_neighbourhoods.index,
    top_10_neighbourhoods.values
)

plt.title("Top 10 Airbnb Neighbourhoods in Mumbai")
plt.xlabel("Number of Airbnb Listings")
plt.ylabel("Neighbourhood")

# Display highest count at the top
plt.gca().invert_yaxis()

plt.tight_layout()

# Save chart
plt.savefig(
    "top_10_neighbourhoods.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nNeighbourhood analysis completed!")


# =====================================
# PROPERTY SIZE ANALYSIS
# =====================================

import matplotlib.pyplot as plt

# Select property size columns
property_columns = ["Bedrooms", "Bathrooms", "Beds"]

# Display descriptive statistics
print("\nProperty Size Analysis:")

print(df[property_columns].describe())

# Display most common values
for column in property_columns:
    print(f"\nMost Common {column}:")
    print(df[column].value_counts().head(10))


# =====================================
# PROPERTY SIZE VISUALIZATION
# =====================================

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

for i, column in enumerate(property_columns):

    axes[i].hist(
        df[column],
        bins=15,
        edgecolor="black"
    )

    axes[i].set_title(f"Distribution of {column}")
    axes[i].set_xlabel(column)
    axes[i].set_ylabel("Number of Listings")

plt.suptitle("Airbnb Property Size Analysis - Mumbai")

plt.tight_layout()

# Save visualization
plt.savefig(
    "property_size_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nProperty size analysis completed!")


# =====================================
# GUEST CAPACITY ANALYSIS
# =====================================

# Calculate guest capacity statistics

print("\nGuest Capacity Analysis:")

print(df["PersonCapacity"].describe())

print("\nGuest Capacity Distribution:")

capacity_counts = df["PersonCapacity"].value_counts().sort_index()

print(capacity_counts)

# Calculate percentages

print("\nGuest Capacity Percentages:")

print(
    (capacity_counts / len(df)) * 100
)


# =====================================
# GUEST CAPACITY BAR CHART
# =====================================

plt.figure(figsize=(9, 5))

plt.bar(
    capacity_counts.index.astype(str),
    capacity_counts.values
)

plt.title("Airbnb Guest Capacity Distribution in Mumbai")
plt.xlabel("Number of Guests")
plt.ylabel("Number of Listings")

plt.tight_layout()

plt.savefig(
    "guest_capacity_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nGuest capacity analysis completed!")


# =====================================
# GUEST FAVOURITE ANALYSIS
# =====================================

# Count Guest Favourite listings

favourite_counts = df["is_GuestFavourite"].value_counts()

print("\nGuest Favourite Distribution:")
print(favourite_counts)

# Calculate percentages

print("\nGuest Favourite Percentages:")
print(df["is_GuestFavourite"].value_counts(normalize=True) * 100)


# =====================================
# GUEST FAVOURITE PIE CHART
# =====================================

plt.figure(figsize=(7, 6))

plt.pie(
    favourite_counts,
    labels=["Not Guest Favourite", "Guest Favourite"]
    if len(favourite_counts) == 2
    else favourite_counts.index.astype(str),
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Guest Favourite Distribution in Mumbai")

plt.savefig(
    "guest_favourite_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# =====================================
# GUEST FAVOURITE BY ROOM TYPE
# =====================================

favourite_by_room = pd.crosstab(
    df["RoomType"],
    df["is_GuestFavourite"]
)

print("\nGuest Favourite Listings by Room Type:")
print(favourite_by_room)


# =====================================
# BAR CHART
# =====================================

favourite_by_room.plot(
    kind="bar",
    figsize=(9, 5)
)

plt.title("Guest Favourite Listings by Room Type")
plt.xlabel("Room Type")
plt.ylabel("Number of Listings")
plt.xticks(rotation=15)
plt.legend(["Not Favourite", "Favourite"])

plt.tight_layout()

plt.savefig(
    "guest_favourite_by_room.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nGuest Favourite analysis completed!")


# =====================================
# SUPERHOST ANALYSIS
# =====================================

# Count Superhost and non-Superhost listings

superhost_counts = df["Host_isSuperhost"].value_counts()

print("\nSuperhost Distribution:")
print(superhost_counts)

# Calculate percentages

print("\nSuperhost Percentages:")
print(df["Host_isSuperhost"].value_counts(normalize=True) * 100)


# =====================================
# 1. SUPERHOST PIE CHART
# =====================================

plt.figure(figsize=(7, 6))

plt.pie(
    superhost_counts,
    labels=superhost_counts.index.astype(str),
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Superhost Distribution in Mumbai")

plt.savefig(
    "superhost_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# =====================================
# 2. SUPERHOST VS GUEST FAVOURITE
# =====================================

superhost_favourite = pd.crosstab(
    df["Host_isSuperhost"],
    df["is_GuestFavourite"]
)

print("\nSuperhost vs Guest Favourite:")
print(superhost_favourite)


# =====================================
# GROUPED BAR CHART
# =====================================

superhost_favourite.plot(
    kind="bar",
    figsize=(9, 5)
)

plt.title("Superhost Status vs Guest Favourite")
plt.xlabel("Is Superhost")
plt.ylabel("Number of Listings")

plt.xticks(rotation=0)

plt.legend(
    ["Not Guest Favourite", "Guest Favourite"]
)

plt.tight_layout()

plt.savefig(
    "superhost_guest_favourite.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nSuperhost analysis completed!")


# =====================================
# NEW LISTING ANALYSIS
# =====================================

# Count new and existing listings

new_listing_counts = df["is_NewListing"].value_counts()

print("\nNew Listing Distribution:")
print(new_listing_counts)

# Calculate percentages

print("\nNew Listing Percentages:")
print(df["is_NewListing"].value_counts(normalize=True) * 100)


# =====================================
# 1. NEW LISTING PIE CHART
# =====================================

plt.figure(figsize=(7, 6))

plt.pie(
    new_listing_counts,
    labels=new_listing_counts.index.astype(str),
    autopct="%1.1f%%",
    startangle=90
)

plt.title("New vs Existing Airbnb Listings in Mumbai")

plt.savefig(
    "new_listing_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# =====================================
# 2. NEW LISTINGS BY ROOM TYPE
# =====================================

new_listing_by_room = pd.crosstab(
    df["RoomType"],
    df["is_NewListing"]
)

print("\nNew Listings by Room Type:")
print(new_listing_by_room)


# =====================================
# GROUPED BAR CHART
# =====================================

new_listing_by_room.plot(
    kind="bar",
    figsize=(9, 5)
)

plt.title("New vs Existing Listings by Room Type")
plt.xlabel("Room Type")
plt.ylabel("Number of Listings")

plt.xticks(rotation=15)

plt.tight_layout()

plt.savefig(
    "new_listing_by_room_type.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nNew listing analysis completed!")


# =====================================
# SELF CHECK-IN ANALYSIS
# =====================================

# Count listings with and without self check-in

checkin_counts = df["Amenity_HasSelfCheckin"].value_counts()

print("\nSelf Check-in Distribution:")
print(checkin_counts)

# Calculate percentages

print("\nSelf Check-in Percentages:")
print(
    df["Amenity_HasSelfCheckin"].value_counts(normalize=True) * 100
)


# =====================================
# 1. SELF CHECK-IN PIE CHART
# =====================================

plt.figure(figsize=(7, 6))

plt.pie(
    checkin_counts,
    labels=checkin_counts.index.astype(str),
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Self Check-in Availability in Mumbai Airbnb Listings")

plt.savefig(
    "self_checkin_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# =====================================
# 2. SELF CHECK-IN BY ROOM TYPE
# =====================================

checkin_by_room = pd.crosstab(
    df["RoomType"],
    df["Amenity_HasSelfCheckin"]
)

print("\nSelf Check-in by Room Type:")
print(checkin_by_room)


# =====================================
# GROUPED BAR CHART
# =====================================

checkin_by_room.plot(
    kind="bar",
    figsize=(9, 5)
)

plt.title("Self Check-in Availability by Room Type")
plt.xlabel("Room Type")
plt.ylabel("Number of Listings")

plt.xticks(rotation=15)

plt.tight_layout()

plt.savefig(
    "selfcheckin_by_room_type.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nSelf check-in analysis completed!")


# =====================================
# REVIEW ACTIVITY ANALYSIS
# =====================================

# Overall review statistics

print("\nReview Activity Statistics:")
print(df["ReviewCount"].describe())


# =====================================
# TOP 10 MOST REVIEWED LISTINGS
# =====================================

top_reviewed = df.nlargest(10, "ReviewCount")[
    ["Airbnb_ListingID", "ListingTitle", "RoomType",
     "Neighbourhood", "ReviewCount"]
]

print("\nTop 10 Most Reviewed Airbnb Listings:")
print(top_reviewed.to_string(index=False))


# =====================================
# 1. TOP 10 REVIEWED LISTINGS BAR CHART
# =====================================

plt.figure(figsize=(11, 6))

plt.barh(
    top_reviewed["Airbnb_ListingID"].astype(str),
    top_reviewed["ReviewCount"]
)

plt.title("Top 10 Most Reviewed Airbnb Listings in Mumbai")
plt.xlabel("Number of Reviews")
plt.ylabel("Airbnb Listing ID")

plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig(
    "top_10_reviewed_listings.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# =====================================
# 2. REVIEW COUNT BY ROOM TYPE
# =====================================

review_by_room = df.groupby("RoomType")["ReviewCount"].mean()

print("\nAverage Reviews by Room Type:")
print(review_by_room)


plt.figure(figsize=(8, 5))

plt.bar(
    review_by_room.index,
    review_by_room.values
)

plt.title("Average Review Count by Room Type")
plt.xlabel("Room Type")
plt.ylabel("Average Number of Reviews")

plt.tight_layout()

plt.savefig(
    "average_reviews_by_room_type.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nReview activity analysis completed!")


# =====================================
# HOST EXPERIENCE ANALYSIS
# =====================================

# Host experience statistics

print("\nHost Experience Statistics:")

print(df["Host_ExperienceYears"].describe())


# =====================================
# AVERAGE REVIEWS BY HOST EXPERIENCE
# =====================================

experience_reviews = (
    df.groupby("Host_ExperienceYears")["ReviewCount"]
    .mean()
)

print("\nAverage Reviews by Host Experience:")

print(experience_reviews)


# =====================================
# 1. HOST EXPERIENCE HISTOGRAM
# =====================================

plt.figure(figsize=(9, 5))

plt.hist(
    df["Host_ExperienceYears"],
    bins=15,
    edgecolor="black"
)

plt.title("Distribution of Airbnb Host Experience in Mumbai")
plt.xlabel("Host Experience (Years)")
plt.ylabel("Number of Listings")

plt.tight_layout()

plt.savefig(
    "host_experience_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# =====================================
# 2. HOST EXPERIENCE VS REVIEWS
# =====================================

plt.figure(figsize=(10, 5))

plt.bar(
    experience_reviews.index.astype(str),
    experience_reviews.values
)

plt.title("Average Reviews by Host Experience")
plt.xlabel("Host Experience (Years)")
plt.ylabel("Average Review Count")

plt.tight_layout()

plt.savefig(
    "host_experience_vs_reviews.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nHost experience analysis completed!")


# =====================================
# FINAL KEY FINDINGS - AIRBNB ANALYSIS
# =====================================

print("\n========== AIRBNB MARKET ANALYSIS: KEY FINDINGS ==========")

# 1. Total listings
print("\n1. TOTAL LISTINGS")
print("Total listings:", len(df))

# 2. Room type distribution
print("\n2. ROOM TYPE DISTRIBUTION")
print(df["RoomType"].value_counts())

# 3. Top 5 neighbourhoods
print("\n3. TOP 5 NEIGHBOURHOODS")
neighbourhoods = df[
    df["Neighbourhood"] != "Not Available"
]["Neighbourhood"].value_counts()

print(neighbourhoods.head(5))

# 4. Guest capacity
print("\n4. GUEST CAPACITY")
print(df["PersonCapacity"].value_counts().sort_index())

# 5. Guest favourites
print("\n5. GUEST FAVOURITES")
print(df["is_GuestFavourite"].value_counts())

# 6. Superhosts
print("\n6. SUPERHOST DISTRIBUTION")
print(df["Host_isSuperhost"].value_counts())

# 7. New listings
print("\n7. NEW LISTINGS")
print(df["is_NewListing"].value_counts())

# 8. Self check-in
print("\n8. SELF CHECK-IN")
print(df["Amenity_HasSelfCheckin"].value_counts())

# 9. Review activity
print("\n9. REVIEW STATISTICS")
print(df["ReviewCount"].describe())

# 10. Property size
print("\n10. PROPERTY SIZE")
print(df[["Bedrooms", "Bathrooms", "Beds"]].describe())

print("\n========== KEY FINDINGS GENERATED ==========")
