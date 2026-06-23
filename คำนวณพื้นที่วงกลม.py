#สูตรคำนวณพื้นที่วงกลม
def calculate_circle( radius ):
    area = 3.14 * ( radius ** 2 )
    return area
#ป้อนข้อมูลรัศมี 
radius = float (input("รัศมียาว : ")) 
result = calculate_circle(radius)
print("พื้นที่วงกลมนี้เท่ากับ : " ,result) 
  