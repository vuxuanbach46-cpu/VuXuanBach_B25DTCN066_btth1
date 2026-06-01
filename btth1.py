cart_items = [
  ["P001", "Dien thoai iPhone 15", 1, 25000000],
  ["P002", "Op lung Silicon", 2, 150000]
]

while True :
  choice = input("""\n====================================================
            SHOPEE CART MANAGEMENT SYSTEM
====================================================
1. Xem chi tiêt giỏ hàng & Tính tổng tiên
2. Thêm sản phẩm mới / Cộng dôn sô lượng
3. Cập nhật sô lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
====================================================
Mời bạn chọn chức năng (1-5) :_""")
   
  if choice.strip() == '' :
    print("Không được để trống")
    continue
  
  try:
    choice = int(choice)
  except ValueError :
    print("Vui lòng nhập số nguyên")
    continue
  
  if choice != 1 and choice !=2 and choice !=3 and choice !=4 and choice != 5:
    print('Vui lòng chọn chức năng 1 -> 5')
    continue
  
  match choice :
    case 1 :
      # split tách ra sẽ trả về chuỗi
      
      print('\n====================================================================================')
      print("                                 CHI TIẾT GIỎ HÀNG                                  ")
      print('====================================================================================')
      print(f'{"STT": <5}| {"Mã SP": <8} | {"Tên Sản Phẩm":<25} | {"SL":<5} | {"Đơn Giá": <15} | {"Thành Tiền":<15}')
      print('------------------------------------------------------------------------------------')
      count = 0 
      total_amount = 0 
      for index, value in enumerate(cart_items):
        
        cart_id, product_name, quantity, unit_price = value
        
        print(f'{index + 1:<5}| {cart_id:<8} | {product_name:<25} | {quantity:<5} | {f"{unit_price:,}đ":<15} | {f"{unit_price * quantity:,}đ":<15}')
        count += 1 
        total_amount += (unit_price * quantity)
      print('------------------------------------------------------------------------------------')
      print(f' -> Tổng số lượng sản phẩm trong giỏ hàng là: {count}')
      print(f" -> Tổng số tiền thanh toán {total_amount:,}đ")      
    case 2 :
      product_id_new = input("Nhập mã sản phẩm: ").strip().upper()
      
      for item in cart_items :
        product_id_check = item[0]
        if product_id_new == product_id_check :
          print("Mã sản phẩm đã tồn tại !!!")
          quantity_new = int(input("Nhập số lượng sản phẩm muốn thêm: "))
          item[2] += quantity_new
          print("Đã cập nhật số lượng thành công")
          break
        else :
          product_name_new = input("Nhập tên sản phẩm mới: ")
          quantity_new = int(input("Nhập số lượng sản phẩm mới: "))
          unit_price_new = float(input('Nhập đơng giá mới: '))
          
          cart_items_new = [product_id_new , product_name_new , quantity_new , unit_price_new]
          
          cart_items.append(cart_items_new)
          print("---- ĐÃ THÊM MỚI THÀNH CÔNG ----")
          break
    case 3 :
      product_id_new = input("Nhập mã sản phẩm: ").strip().upper()
      
      check = False 
      
      for item in cart_items :
        product_id_check = item[0]
        if product_id_new == product_id_check :
          quantity_new = int(input("Nhập số lượng sản phẩm muốn thêm: "))
          item[2] += quantity_new
          print("Đã cập nhật số lượng thành công")
          check == True
          break
      if check == False :
        print("Không tìm thấy mã sản phẩm")  
          
    case 4 :
      product_id_delete =  input("Nhập mã sản phẩm muốn xóa: ").strip().upper()
      
      check = False
      
      for index , value in enumerate(cart_items) :
        product_id_check = value[0]
        if product_id_delete == product_id_check :
          value_delete = cart_items.pop(index)
          print(f"Đã xóa thành công {value_delete}")
          check == True
          break
        
      if check == False :
        print("Không tìm thấy mã sản phẩm muốn xóa")  
          
    case 5 :
      print('Thoát ')
      break
    
    
# input : Nhập lựa chọn choice . và các mã sp để có thể tìm kiếm cập nhập và xóa
# output : trả về lựa chọn phù hợp với choice , các kết quả và danh sách sau khi cập nhật , sau khi xóa . tính tổng thành tiền của từng sản phẩm
# sử dụng vòng lặp để có thể lấy ra từng value của list . sau đó lây tiếp id của list để so sánh vói id người dùng nhập vào . để lấy đc thì sử dụng enumrate lấy index và lấy giá trị so sanh luôn