# opened_file = open('googleplaystore.csv', encoding='utf8')
# read_file = reader(opened_file)     
# android = list(read_file)
# print(android[0]) # header row

# if android[1:] == 'App':
#     del android[0] 

# reviews_max = {}

# for row in android:
#     name = row[0]
#     n_reviews = float(row[3])

#     if name in reviews_max:
#         if n_reviews > reviews_max[name]:
#             reviews_max[name] = n_reviews
#     else:
#         reviews_max[name] = n_reviews





# ios_header = ios[0]
# ios = ios[1:]

# ios_english = []

# for app in ios:
#     name = app[1]   # App name is in column 1 for iOS
#     if is_english(name):
#         ios_english.append(app)

# ios_clean = []

# for app in ios_english:
#     price = app[4]
#     if price == '0.0':
#         ios_clean.append(app)
#     explore_data(ios_clean, 0, 5, True)




# for app in ios:
#     name = app[1]   # App name is in column 1 for iOS
#     if is_english(name):
#         ios_english.append(app)




from csv import reader

# Load Google Play dataset
opened_file = open('googleplaystore.csv', encoding='utf8')
read_file = reader(opened_file)
android = list(read_file)

# Load Apple Store dataset
opened_file = open('AppleStore.csv', encoding='utf8')
read_file = reader(opened_file)
ios = list(read_file)


#Explore the datasets
def explore_data(dataset, start, end, rows_and_columns=False):
    dataset_slice = dataset[start:end]
    for row in dataset_slice:
        print(row)
        print('\n')
    if rows_and_columns:
        print('Number of rows:', len(dataset))
        print('Number of columns:', len(dataset[0]))

# Explore
explore_data(android, 0, 5, True)
explore_data(ios, 0, 5, True)

#Remove the broken row in Google Play dataset
print(android[10472])
del android[10472]

# Remove header row from the Google Play dataset
android = android[1:]

#Remove Duplicate Android Apps(Entries)



# Build dictionary of max reviews per app
reviews_max = {}

for row in android:
    name = row[0]
    n_reviews = row[3]

    # Skip rows with missing or invalid review numbers
    if n_reviews.isdigit():
        n_reviews = float(n_reviews)
    else:
        continue

    if name in reviews_max:
        if n_reviews > reviews_max[name]:
            reviews_max[name] = n_reviews
    else:
        reviews_max[name] = n_reviews

# Build cleaned dataset
android_clean = []
already_added = []

for row in android:
    name = row[0]
    n_reviews = row[3]
    
    # Skip rows with missing or invalid review numbers
    if n_reviews.isdigit():
        n_reviews = float(n_reviews)
    else:
        continue
        
    if (reviews_max[name] == n_reviews) and (name not in already_added):
        android_clean.append(row)
        already_added.append(name)



# Remove Non-English Apps
def is_english(string):
    non_ascii = 0
    for character in string:
        if ord(character) > 127:
            non_ascii += 1
    return non_ascii <= 3

# Android English apps
android_english = []
for app in android_clean:
    if is_english(app[0]):
        android_english.append(app)

# Remove iOS header
ios_header = ios[0]
ios = ios[1:]

# iOS English apps
ios_english = []
for app in ios:
    if is_english(app[1]):
        ios_english.append(app)
# Confirm the number of English apps in each dataset
print("Number of English apps in Google Play dataset:", len(android_english))  
print("Number of English apps in Apple Store dataset:", len(ios_english))  

#Keep only freee Apps 
# Android free apps
android_final = []
for app in android_english:
    if app[7] == '0':
        android_final.append(app)

# iOS free apps
ios_final = []
for app in ios_english:
    if app[4] == '0.0':
        ios_final.append(app)

#Frequency Tables(Most common Genres )

def freq_table(dataset, index):
    table = {}
    total = 0
    for row in dataset:
        total += 1
        value = row[index]
        if value in table:
            table[value] += 1
        else:
            table[value] = 1
    table_percentages = {}
    for key in table:
        table_percentages[key] = (table[key] / total) * 100
    return table_percentages

def display_table(dataset, index):
    table = freq_table(dataset, index)
    table_display = []
    for key in table:
        table_display.append((table[key], key))
    table_sorted = sorted(table_display, reverse=True)
    for entry in table_sorted:
        print(entry[1], ':', entry[0])

# Android categories
display_table(android_final, 1)

# iOS genres
display_table(ios_final, 11)


#Most Popular Android Genres(By Installs)
categories = freq_table(android_final, 1)

for category in categories:
    total = 0
    count = 0
    for app in android_final:
        if app[1] == category:
            installs = app[5].replace(',', '').replace('+', '')
            total += int(installs)
            count += 1
    print(category, ':', total / count)


#Most Popular iOS Genres(By User Ratings)
genres = freq_table(ios_final, 11)

for genre in genres:
    total = 0
    count = 0
    for app in ios_final:
        if app[11] == genre:
            total += float(app[5])  # rating_count_tot
            count += 1
    print(genre, ':', total / count)








































# Remove the header row
# android_header = android[0]
# android = android[1:]

# # Function to clean review numbers
# def clean_reviews(value):
#     value = value.strip()

#     # Case 1: Pure digits
#     if value.isdigit():
#         return float(value)

#     # Case 2: Values like "3.0M" or "1.5K"
#     if value.endswith("M"):
#         return float(value[:-1]) * 1_000_000
#     if value.endswith("K"):
#         return float(value[:-1]) * 1_000

#     # Invalid values → return None
#     return None


# # Build dictionary of max reviews per app
# reviews_max = {}

# for row in android:
#     name = row[0]
#     n_reviews = clean_reviews(row[3])

#     # Skip invalid rows
#     if n_reviews is None:
#         continue

#     if name in reviews_max:
#         if n_reviews > reviews_max[name]:
#             reviews_max[name] = n_reviews
#     else:
#         reviews_max[name] = n_reviews


# #Remove Duplicate Android Apps
# # Find max reviews per app
# reviews_max = {}

# # Skip rows with missing or invalid review numbers
# # Build a dictionary with the highest number of reviews for each app
# reviews_max = {}

# for row in android:
#     name = row[0]
#     n_reviews = row[3]

#     # Skip rows with missing or invalid review numbers
#     if n_reviews.isdigit():
#         n_reviews = float(n_reviews)
#     else:
#         continue

#     if name in reviews_max:
#         if n_reviews > reviews_max[name]:
#             reviews_max[name] = n_reviews
#     else:
#         reviews_max[name] = n_reviews



# # Remove header row
# android_header = android[0]
# android = android[1:]

# android_clean = []
# already_added = []

# for row in android:
#     name = row[0]
#     n_reviews = row[3]

#     # Skip rows with invalid review values
#     if not n_reviews.isdigit():
#         continue

#     n_reviews = float(n_reviews)

#     # Keep only rows that match the highest review count
#     if (reviews_max[name] == n_reviews) and (name not in already_added):
#         android_clean.append(row)
#         already_added.append(name)





