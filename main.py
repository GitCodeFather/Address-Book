import re
from pprint import pprint
# читаем адресную книгу в формате CSV в список contacts_list
import csv


def format_phone(phone):
    extension = ""
    match = re.search(r"доб\.?\s*(\d+)", phone)

    if match:
        extension = f" доб.{match.group(1)}"

    phone_without_ext = re.sub(r"доб\.?\s*\d+", "", phone)
    clean_phone = re.sub(r"\D", "", phone_without_ext)

    if not clean_phone:
        return phone

    if len(clean_phone) != 11:
        return None

    if clean_phone[0] == "8":
        clean_phone = "7" + clean_phone[1:]

    new_phone = f"+7({clean_phone[1:4]}){clean_phone[4:7]}-{clean_phone[7:9]}-{clean_phone[9:11]}"
    return new_phone + extension


def merge_contacts(old, new):

    for i in range(len(old)):
        if old[i] == "" and new[i] != "":
            old[i] = new[i]
    return old


with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)
pprint(contacts_list)

for row in contacts_list[1:]:
    parts = " ".join(row[:3]).split()

    if len(parts) < 3:
        for _ in range(3 - len(parts)):
            parts.append("")

    row[:3] = parts


for row in contacts_list[1:]:
    phone = format_phone(row[5])

    if phone:
        row[5] = phone


contacts_dict = {}

for row in contacts_list[1:]:
    key = (row[0], row[1])

    if key in contacts_dict:
        contacts_dict[key] = merge_contacts(contacts_dict[key], row)
    else:
        contacts_dict[key] = row

contacts_list = [contacts_list[0]] + list(contacts_dict.values())

with open("phonebook.csv", "w", encoding="utf-8") as f:
    datawriter = csv.writer(f, delimiter=',')
    # Вместо contacts_list подставьте свой список
    datawriter.writerows(contacts_list)
