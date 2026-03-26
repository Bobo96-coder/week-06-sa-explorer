#1. Display a welcome message and list all 9 SA provinces
print("=== SA Data Explorer ===")

#2. Ask the user to type a province name
province=input("What province would you like to explore? ")
print()

#3. Match the input (case-insensitive using .lower()) to province data using if/elif/else
if province == "Gauteng".lower():
    print("=== Gauteng ===")
    print(f"Capital city:        {"Johannesburg":<12}")
    print(f"Population:          {"16,100,000":<12}")
    print(f"Area km²:            {"18,178":<12}")
    print(f"Languages:           {"Zulu, English, Afrikaans":<12}")
elif province == "Western Cape".lower():
    print("=== Western Cape ===")
    print(f"Capital city:        {"Cape Town":<12}")
    print(f"Poppulation:         {"7,400,000":<12}")
    print(f"Area km²:            {"129,449":<12}")
    print(f"Languages:           {"Afrikaans, Englosh, Xhosa":<12}")
elif province == "Kwazulu-Natal".lower():
    print("=== Kwazulu-Natal ===")
    print(f"Capital city:        {"Pietermaritzburg":<12}")
    print(f"Poppulatiom:         {"11,500,000":<12}")
    print(f"Area km²:            {"94,361":<12}")
    print(f"Languages:           {"Zulu, English":<12}")
elif province == "Eastern Cape".lower():
    print("=== Eastern Cape ===")
    print(f"Capital city:         {"Bhihso":<12}")
    print(f"Poppulation:          {"6,700,000":<12,}")
    print(f"Area km²:             {"168,966":<12}")
    print(f"Languages:            {"Xhosa, Afrikaans, English":<12}")
elif province == "Free State".lower():
    print("=== Free State ===")
    print(f"Capital city:          {"Bloemfontein":<12}")
    print(f"Poppulation:           {"2,900,000":<12,}")
    print(f"Area km²:              {"129,825":<12}")
    print(f"Languages:             {"Sesotho, Afrikaans":<12}")
elif province == "Limpopo".lower():
    print("=== Limpopo ===")
    print(f"Capital city:           {"Polokwane":<12}")
    print(f"Poppulation:            {"5,900,000":<12,}")
    print(f"Area km²:               {"125,754":<12}")
    print(f"Languages:              {"Sepedi, Tsonga, Venda":<12}")
elif province == "Mpumalanha".lower():
    print("=== Mpumalanga ===")
    print(f"Capital City:            {"Mbombela":<12}")
    print(f"Poppulation:             {"4,700,000":<12,}")
    print(f"Area km²:                {"76,459":<12}")
    print(f"Languages:               {"Swazi, Zulu, Ndebele":<12}")


#4. Display formatted information: capital city, population (with comma separators), area in km², and main languages
#5. Handle invalid input with a friendly 'Province not found' message
#6. Ask if the user wants to explore another province (yes/no)