alfabeth_lower = "abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz"
alfabeth_upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZ"
cipher = "cvpbPGS{arkg_gvzr_V'yy_gel_2_ebhaqf_bs_ebg13_45559noq}"
message = ""
for letter in cipher:
    if letter in alfabeth_lower:
        message += alfabeth_lower[alfabeth_lower.index(letter)+13]
    elif letter in alfabeth_upper:
        message += alfabeth_upper[alfabeth_upper.index(letter)+13]
    else:
        message += letter
print(message)