import hashlib


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()



def check_weak_password(password):
    try:
        with open("wordlist.txt", "r", encoding="utf-8") as f:
            weak_passwords = f.read().splitlines()
    except FileNotFoundError:
        print("Không tìm thấy wordlist.txt")
        return

    if password in weak_passwords:
        print("❌ MẬT KHẨU RẤT YẾU (có trong database hacker)")
        return True
    return False


def password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c in "!@#$%^&*" for c in password):
        score += 1

    return score


print("=== PASSWORD SECURITY CHECKER ===")

username = input("Username: ")
password = input("Password: ")

hashed = hash_password(password)

print("\nSHA256:", hashed)


if check_weak_password(password):
    pass
else:
    strength = password_strength(password)

    if strength <= 1:
        print("⚠ Mật khẩu yếu")
    elif strength == 2:
        print("⚠ Mật khẩu trung bình")
    else:
        print("✔ Mật khẩu mạnh")