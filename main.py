# 1. Endpoint hiện tại trong source code: 
# GET /student

# 2. Vì sao gọi GET /students bị lỗi 404 Not Found?
# Do code chỉ cấu hình đường dẫn "/student" (số ít). Khi tester gọi "/students" 
# (số nhiều), FastAPI không tìm thấy định tuyến nào khớp nên trả về lỗi 404.

# 3. Vì sao tên endpoint /student chưa phù hợp?
# Theo chuẩn RESTful API, API lấy danh sách (collection) phải dùng danh từ số nhiều. 
# Dùng "/student" (số ít) thường gây hiểu nhầm là thao tác trên một đối tượng duy nhất.

# 4. Vì sao dòng return students[0] chưa đúng nghiệp vụ?
# students[0] chỉ xuất ra phần tử đầu tiên của mảng. Yêu cầu là lấy toàn bộ 
# danh sách sinh viên, nên trả về 1 đối tượng là sai logic.

# 5. API đúng theo yêu cầu:
# GET /students

from fastapi import FastAPI
app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]
@app.get("/students")
def get_all_students():
    return students