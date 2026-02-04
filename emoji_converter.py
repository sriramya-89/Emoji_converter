import emoji

# Pre-load the data
DB = emoji.EMOJI_DATA

print("--- 🔄 Two-Way Converter Started ---")

while True:
    user_input = input("Enter text or emoji (type 'exit' to stop): ").strip()
    
    if user_input.lower() == 'exit':
        break
    if not user_input:
        continue

    # Try Emoji -> Text
    as_text = emoji.demojize(user_input)
    
    # Try Text -> Emoji (Direct Search)
    search_term = user_input.replace(":", "").replace(" ", "_").lower()
    found_emoji = None
    for icon, info in DB.items():
        if search_term == info['en'].strip(":").lower():
            found_emoji = icon
            break

    if as_text != user_input:
        print(f"Result: {as_text}")
    elif found_emoji:
        print(f"Result: {found_emoji}")
    else:
        # If no exact match, show suggestions
        matches = [icon for icon, info in DB.items() if search_term in info['en'].lower()]
        if matches:
            print(f"Matches: {' '.join(matches[:5])}")
        else:
            print(f"No match found for '{user_input}'")