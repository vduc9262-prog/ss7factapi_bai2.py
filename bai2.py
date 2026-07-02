
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

class StatusUpdate(BaseModel):
    status: str

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    return next((o for o in orders_db if o["id"] == order_id), None)

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    
    if not order:
        print("Order not found!") 
        
    if data.status not in ["PENDING", "SHIPPING", "DELIVERED"]:
        return {"error": "Trạng thái không hợp lệ"} 
        
    if order:
        order["status"] = data.status

    return {"statusCode": 200, "message": "Cập nhật thành công", "data": order}



# 1
# Kết quả hiện tại (Mã HTTP + Body): HTTP 200 OK 

# Kết quả đúng mong muốn: HTTP 404 Not Found  {"detail":"Order not found"}

# Lỗi phát hiện: API chỉ dùng print() để báo lỗi mà không dừng chương trình bằng HTTPException. Luồng xử lý vẫn tiếp tục chạy và trả về thông báo thành công dù đơn hàng không tồn tại.

	
# 2


# Kết quả hiện tại (Mã HTTP + Body):HTTP 200 OK

# Kết quả đúng mong muốn: HTTP 400 Bad Request 

# Lỗi phát hiện: API trả lỗi dưới dạng JSON nhưng vẫn dùng mã HTTP 200 OK, không tuân thủ chuẩn RESTful API. Cần dùng HTTPException để trả về mã lỗi phù hợp và ngăn dữ liệu sai được xử lý tiếp.

