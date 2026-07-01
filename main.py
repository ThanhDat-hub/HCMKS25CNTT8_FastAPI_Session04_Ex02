from fastapi import FastAPI

app = FastAPI()

orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]

@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    print(f"Nhận request với status = {status}")

    # Danh sách trạng thái hợp lệ
    valid_status = ["pending", "paid", "cancelled"]

    # Kiểm tra hợp lệ
    if status not in valid_status:
        print("Trạng thái không hợp lệ")
        return {
            "message": "Trạng thái đơn hàng không hợp lệ"
        }

    # Lọc đơn hàng theo status
    result = []
    for order in orders:
        if order["status"] == status:
            result.append(order)

    print(f"Kết quả lọc: {result}")
    return result