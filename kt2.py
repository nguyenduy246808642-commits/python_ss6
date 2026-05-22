pass_word = "123456"
count = False

for i in range(1, 4):
    print(f"Lượt thứ {i}")
    inp_user = input("Nhập mật khẩu: ")

    if(inp_user == pass_word):
        print("Đăng nhập thành công")
        count = True
        break
    else:
        print("Mật khẩu sai vui lòng đăng nhập lại")
if(count == False):
    print("Tài khoản đã bị khóa")

print("Kết thúc trò chơi")