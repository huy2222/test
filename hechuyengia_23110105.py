# co so tri thuc
def Slove_choose(time_of_day, soupOrdry):
    if time_of_day == "sang" and soupOrdry == "kho":
       return "Banh mi"
    if time_of_day == "sang" and soupOrdry == "nuoc":
       return "Banh canh"
    if time_of_day == "trua" and soupOrdry == "kho":
       return "Com tam"
    if time_of_day == "trua" and soupOrdry == "nuoc":
       return "Hu tieu"
    if time_of_day == "toi" and soupOrdry == "kho":
       return "Bun dau"
    if time_of_day == "toi" and soupOrdry == "nuoc":
       return "Pho"
    return "Du lieu khong ton tai"
# may suy luan
time_of_day = input("Chon buoi trong ngay(sang, trua, toi): ").strip().lower()
soupOrdry = input("Chon mon kho hay mon nuoc(kho, nuoc): ").strip().lower()
answer = Slove_choose(time_of_day, soupOrdry)
print("Day la ket qua: ", answer)


