#dictionary

phone_number=input("phone: ") #1234 => 0 1 2 3
digit_translation={
    "1": "one", #[0]
    "2": "two", #[1]
    "3": "three",#[2]
    "4": "four", #[3]
}
output=" "
for item in phone_number:
    output+=digit_translation.get(item,"!")+ " "
print(output)

