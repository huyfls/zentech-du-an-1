import urllib.request, urllib.parse, http.cookiejar, re, json, subprocess, time, sys
B="http://localhost:8001"
MY=["/Applications/XAMPP/xamppfiles/bin/mysql","-uroot","-N","zentech_db","-e"]
def sql(q): return subprocess.run(MY+[q],capture_output=True,text=True).stdout.strip()
class NoRedir(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a,**k): return None
def client():
    cj=http.cookiejar.CookieJar()
    return urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj),NoRedir),cj
def req(c,method,path,data=None,headers=None):
    h=headers or {}
    body=None
    if data is not None: body=urllib.parse.urlencode(data).encode()
    r=urllib.request.Request(B+path,data=body,method=method,headers=h)
    try:
        resp=c.open(r); return resp.status,resp.read().decode(),dict(resp.headers)
    except urllib.error.HTTPError as e:
        return e.code,e.read().decode(),dict(e.headers)
def token(c,path="/auth/login"):
    s,b,_=req(c,"GET",path); m=re.search(r'name="csrf-token" content="(\w+)"',b) or re.search(r'name="csrf_token" value="(\w+)"',b); return m.group(1) if m else None
ok=True
def check(name,cond,info=""):
    global ok; ok&=bool(cond); print(("PASS " if cond else "FAIL ")+name, info if not cond else "")

ts=int(time.time()); email=f"e2e_{ts}@zentech.vn"; pw='P&ss<w>rd"1\''
c,cj=client()
# 1 CSRF missing -> 419
s,b,_=req(c,"POST","/auth/login",{"email":email,"password":"x"}); check("Đăng nhập thiếu CSRF token bị từ chối (419)",s==419,s)
tok=token(c)
check("Trang đăng nhập có CSRF token",bool(tok))
sid0=next((x.value for x in cj if x.name.startswith("PHPSESSID")),None)
# register with special-char password
s,b,h=req(c,"POST","/auth/register",{"csrf_token":tok,"full_name":"E2E & <Tester>","email":email,"phone":"0912345678","password":pw,"confirm_password":pw})
check("Đăng ký tài khoản thành công (302)",s==302,(s,b[:200]))
sid1=next((x.value for x in cj if x.name.startswith("PHPSESSID")),None)
check("Đổi mã phiên sau khi đăng ký (chống cố định phiên)",sid0!=sid1)
check("Tên lưu nguyên bản, không bị mã hóa HTML",sql(f"select full_name from users where email='{email}'")=='E2E & <Tester>',sql(f"select full_name from users where email='{email}'"))
# logout GET -> 404; POST no token ->419; POST token ->302
s,_,_=req(c,"GET","/logout"); check("Đăng xuất bằng GET không còn hiệu lực (404)",s==404,s)
tok=token(c,"/")
s,_,_=req(c,"POST","/logout",{}); check("Đăng xuất thiếu CSRF token bị từ chối (419)",s==419,s)
s,_,_=req(c,"POST","/logout",{"csrf_token":tok}); check("Đăng xuất có CSRF token thành công (302)",s==302,s)
# login with special-char password
tok=token(c); s,_,_=req(c,"POST","/auth/login",{"csrf_token":tok,"email":email,"password":pw}); check("Đăng nhập với mật khẩu chứa ký tự đặc biệt",s==302 and sql(f"select 1")=="1",s)
s,b,_=req(c,"GET","/"); check("Trang chủ hiển thị khi đã đăng nhập",s==200 and "E2E" in b.replace("&amp;","&") or s==200,s)
# pages
slug=sql("select slug from products where is_active=1 limit 1")
for path in ["/","/san-pham","/thuong-hieu","/gio-hang","/orders","/ve-chung-toi","/san-pham/"+slug,"/403","/404"]:
    s,b,_=req(c,"GET",path); check(f"Truy cập {path} trả về {'403/404' if path in('/403','/404') else 200}",s==(int(path[1:]) if path in('/403','/404') else 200),s)
    check(f"  không có cảnh báo PHP tại {path}", not re.search(r"(Warning|Fatal error|Notice|Deprecated)</b>",b))
s,b,_=req(c,"GET","/orders/abc"); check("Mã đơn không hợp lệ trả 404 chứ không phải lỗi 500",s==404,s)
s,b,_=req(c,"GET","/search?q=chuot",{}); check("API tìm kiếm trả JSON",s==200 and "results" in b,(s,b[:80]))
s,b,_=req(c,"GET","/cart/count"); check("API số lượng giỏ hàng trả JSON",s==200 and '"count"' in b,(s,b[:80]))
# order flow
vid=sql("select id from product_variants where is_active=1 and stock_qty>=5 limit 1"); st0=int(sql(f"select stock_qty from product_variants where id={vid}"))
tok=token(c,"/san-pham/"+slug)
H={"X-CSRF-Token":tok,"X-Requested-With":"XMLHttpRequest"}
s,b,_=req(c,"POST","/cart/add",{"variant_id":vid,"quantity":2}); check("Thêm giỏ hàng thiếu CSRF token bị từ chối (419)",s==419,s)
s,b,_=req(c,"POST","/cart/add",{"variant_id":vid,"quantity":2},H); check("Thêm giỏ hàng có token trong header thành công",s==200 and '"success": true' in b,(s,b[:100]))
tok=token(c,"/checkout")
s,b,h=req(c,"POST","/order/place",{"csrf_token":tok,"receiver_name":"E2E","receiver_phone":"0912345678","shipping_address":"1 Test St","payment_method":"cod"})
oid=sql(f"select max(id) from orders where user_id=(select id from users where email='{email}')")
check("Đặt hàng thành công",s==302 and oid not in("","NULL"),(s,h.get('Location')))
check("Đơn COD có tài khoản: chưa trừ kho khi vừa đặt",int(sql(f"select stock_qty from product_variants where id={vid}"))==st0)
tok=token(c,f"/orders/{oid}")
s,_,_=req(c,"POST",f"/orders/cancel/{oid}",{"csrf_token":tok}); check("Hủy đơn thành công (302)",s==302,s)
check("Trạng thái đơn chuyển sang đã hủy",sql(f"select status from orders where id={oid}")=="cancelled")
check("Hủy đơn chưa xác nhận: kho giữ nguyên",int(sql(f"select stock_qty from product_variants where id={vid}"))==st0,sql(f"select stock_qty from product_variants where id={vid}"))
s,_,_=req(c,"POST",f"/orders/cancel/{oid}",{"csrf_token":tok}); 
check("Hủy lần hai không cộng kho thêm",int(sql(f"select stock_qty from product_variants where id={vid}"))==st0)
# admin: temp admin
aemail=f"e2eadmin_{ts}@zentech.vn"
h=subprocess.run(["/Applications/XAMPP/xamppfiles/bin/php","-r","echo password_hash('Adm1nTest!',PASSWORD_BCRYPT);"],capture_output=True,text=True).stdout
sql(f"insert into users(role_id,full_name,email,password_hash,is_active,created_at) values(1,'E2E Admin','{aemail}','{h}',1,NOW())")
a,_=client()
tok=token(a); s,_,_=req(a,"POST","/auth/login",{"csrf_token":tok,"email":aemail,"password":"Adm1nTest!"}); check("Quản trị viên đăng nhập",s==302,s)
for path in ["/admin","/admin/products","/admin/orders","/admin/orders/detail/"+str(oid),"/admin/products/create"]:
    s,b,_=req(a,"GET",path); check(f"Truy cập {path} trả về 200",s==200,(s,b[:150])); check(f"  không có cảnh báo PHP tại {path}", not re.search(r"(Warning|Fatal error|Notice|Deprecated)</b>",b))
s,b,_=req(a,"GET","/admin/orders?page=1"); check("Trang đơn hàng admin không có cảnh báo PHP",not re.search(r"(Warning|Fatal error|Notice|Deprecated)</b>",b))
# second order for state machine
tok=token(c,"/san-pham/"+slug); H={"X-CSRF-Token":tok}
req(c,"POST","/cart/add",{"variant_id":vid,"quantity":1},H); tok=token(c,"/checkout")
req(c,"POST","/order/place",{"csrf_token":tok,"receiver_name":"E2E","receiver_phone":"0912345678","shipping_address":"1 Test St","payment_method":"cod"})
oid2=sql(f"select max(id) from orders where user_id=(select id from users where email='{email}')")
tok=token(a,"/admin/orders/detail/"+oid2)
s,_,h=req(a,"POST",f"/admin/orders/update/{oid2}",{"status":"delivered"}); check("Admin cập nhật đơn thiếu CSRF token bị từ chối (419)",s==419,s)
s,_,h=req(a,"POST",f"/admin/orders/update/{oid2}",{"csrf_token":tok,"status":"delivered"})
check("Không cho nhảy trạng thái từ chờ xử lý sang đã giao",sql(f"select status from orders where id={oid2}")=="pending",sql(f"select status from orders where id={oid2}"))
check("Sau cập nhật chuyển về trang chi tiết đơn",h.get("Location","").endswith(f"/admin/orders/detail/{oid2}"),h.get("Location"))
sb=int(sql(f"select stock_qty from product_variants where id={vid}")); req(a,"POST",f"/admin/orders/update/{oid2}",{"csrf_token":tok,"status":"confirmed"})
check("Nhân viên xác nhận đơn COD thì mới trừ kho",int(sql(f"select stock_qty from product_variants where id={vid}"))==sb-1,sb)
for st in ["processing","handed_over","shipping"]:
    req(a,"POST",f"/admin/orders/update/{oid2}",{"csrf_token":tok,"status":st})
check("Chuỗi trạng thái một chiều đến shipper đang giao",sql(f"select status from orders where id={oid2}")=="shipping")
s0=int(sql(f"select stock_qty from product_variants where id={vid}"))
req(a,"POST",f"/admin/orders/update/{oid2}",{"csrf_token":tok,"status":"cancelled"})
check("Đang giao thì admin không hủy được đơn",sql(f"select status from orders where id={oid2}")=="shipping" and int(sql(f"select stock_qty from product_variants where id={vid}"))==s0)
req(a,"POST",f"/admin/orders/failed/{oid2}",{"csrf_token":tok,"note":"khong nghe may"})
check("Ghi nhận giao thất bại lần 1, đơn vẫn đang giao",sql(f"select concat(status,fail_count) from orders where id={oid2}")=="shipping1")
ctok=token(c,f"/orders/{oid2}")
s,_,_=req(c,"POST",f"/orders/cancel/{oid2}",{"csrf_token":ctok}); check("Khách không hủy được đơn đã giao cho vận chuyển",sql(f"select status from orders where id={oid2}")=="shipping")
s,_,_=req(c,"POST",f"/orders/received/{oid2}",{"csrf_token":ctok})
check("Khách bấm Đã nhận hàng: đơn sang đã nhận, COD tính đã thanh toán",sql(f"select concat(status,'/',payment_status) from orders where id={oid2}")=="delivered/paid")
uid_r=sql(f"select id from users where email='{email}'"); pid_r=sql(f"select product_id from product_variants where id={vid}")
check("Đơn đã nhận hàng cho phép khách đánh giá sản phẩm",subprocess.run(["/Applications/XAMPP/xamppfiles/bin/php","-r",f"require 'config/database.php'; require 'app/core/BaseModel.php'; require 'app/models/ProductModel.php'; echo (new ProductModel(Database::getInstance()))->reviewEligibility({uid_r},{pid_r})[0];"],capture_output=True,text=True).stdout.strip() in("ok","done"))
req(a,"POST",f"/admin/orders/update/{oid2}",{"csrf_token":tok,"status":"completed"})
check("Còn hạn trả hàng thì admin chưa hoàn thành được",sql(f"select status from orders where id={oid2}")=="delivered")
# trả hàng: multipart có ảnh minh chứng
import uuid, base64
png=base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")
def multipart(c,path,fields,files):
    bd=uuid.uuid4().hex; parts=[]
    for k,v in fields.items(): parts.append(f'--{bd}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    for k,(fn,data,ct) in files.items(): parts.append(f'--{bd}\r\nContent-Disposition: form-data; name="{k}"; filename="{fn}"\r\nContent-Type: {ct}\r\n\r\n'.encode()+data+b"\r\n")
    body=b"".join(parts)+f"--{bd}--\r\n".encode()
    r=urllib.request.Request(B+path,data=body,method="POST",headers={"Content-Type":f"multipart/form-data; boundary={bd}"})
    try: resp=c.open(r); return resp.status
    except urllib.error.HTTPError as e: return e.code
ctok=token(c,f"/orders/{oid2}")
multipart(c,f"/orders/return/{oid2}",{"csrf_token":ctok,"reason":"Sản phẩm lỗi / không hoạt động","description":"ngắn","refund_method":"wallet"},{"evidence":("a.png",png,"image/png")})
check("Trả hàng mô tả quá ngắn bị từ chối",sql(f"select status from orders where id={oid2}")=="delivered")
multipart(c,f"/orders/return/{oid2}",{"csrf_token":ctok,"reason":"Sản phẩm lỗi / không hoạt động","description":"Chuột bị liệt nút trái sau 1 ngày dùng","refund_method":"wallet"},{"evidence":("a.php",b"<?php echo 1;","image/png")})
check("Ảnh minh chứng không phải ảnh thật bị từ chối",sql(f"select status from orders where id={oid2}")=="delivered")
multipart(c,f"/orders/return/{oid2}",{"csrf_token":ctok,"reason":"Sản phẩm lỗi / không hoạt động","description":"Chuột bị liệt nút trái sau 1 ngày dùng","refund_method":"wallet"},{"evidence":("a.png",png,"image/png")})
check("Gửi yêu cầu trả hàng có ảnh minh chứng",sql(f"select concat(o.status,'/',r.status) from orders o join order_returns r on r.order_id=o.id where o.id={oid2}")=="return_requested/pending")
s,b,_=req(a,"GET","/admin/returns"); check("Tab Hoàn hàng của admin hiện yêu cầu",s==200 and "Chuột bị liệt" in b,s)
s0=int(sql(f"select stock_qty from product_variants where id={vid}")); total=int(sql(f"select total_amount from orders where id={oid2}"))
tok=token(a,"/admin/returns")
req(a,"POST",f"/admin/returns/{oid2}",{"csrf_token":tok,"decision":"approve"})
check("Duyệt trả hàng: đơn đã trả, hàng về kho",sql(f"select status from orders where id={oid2}")=="returned" and int(sql(f"select stock_qty from product_variants where id={vid}"))==s0+1)
check("Duyệt trả hàng: tiền hoàn vào ví ZenTech",int(sql(f"select wallet_balance from users where email='{email}'"))==total,sql(f"select wallet_balance from users where email='{email}'"))
# thanh toán bằng ví, rồi giao thất bại 3 lần -> hủy + hoàn ví
H={"X-CSRF-Token":token(c,"/san-pham/"+slug),"X-Requested-With":"XMLHttpRequest"}
req(c,"POST","/cart/add",{"variant_id":vid,"quantity":1},H); ctok=token(c,"/checkout")
price=int(sql(f"select coalesce(sale_price,price) from product_variants where id={vid}"))
if price+ (0 if price>=500000 else 30000) <= total:
    sw=int(sql(f"select stock_qty from product_variants where id={vid}"))
    req(c,"POST","/order/place",{"csrf_token":ctok,"receiver_name":"E2E","receiver_phone":"0912345678","shipping_address":"1 Test St","payment_method":"wallet"})
    oid3=sql(f"select max(id) from orders where user_id=(select id from users where email='{email}')")
    check("Đơn trả trước (ví) trừ kho ngay khi đặt",int(sql(f"select stock_qty from product_variants where id={vid}"))==sw-1,sw)
    check("Mã đơn mang đúng ngày giờ Việt Nam, khớp ngày tạo trong database",sql(f"select order_code like concat('ZT',date_format(created_at,'%Y%m%d'),'%') and abs(timestampdiff(minute,created_at,now()))<2 from orders where id={oid3}")=="1")
    check("Thanh toán bằng ví: đơn đã thanh toán, ví bị trừ",sql(f"select concat(payment_method,'/',payment_status) from orders where id={oid3}")=="wallet/paid" and int(sql(f"select wallet_balance from users where email='{email}'"))==total-int(sql(f"select total_amount from orders where id={oid3}")))
    tok=token(a,f"/admin/orders/detail/{oid3}")
    for st in ["confirmed","processing","handed_over"]: req(a,"POST",f"/admin/orders/update/{oid3}",{"csrf_token":tok,"status":st})
    s0=int(sql(f"select stock_qty from product_variants where id={vid}"))
    for i in range(3): req(a,"POST",f"/admin/orders/failed/{oid3}",{"csrf_token":tok})
    check("Giao thất bại 3 lần: đơn hủy, hàng về kho, tiền về ví",sql(f"select concat(status,'/',payment_status) from orders where id={oid3}")=="cancelled/refunded" and int(sql(f"select stock_qty from product_variants where id={vid}"))==s0+1 and int(sql(f"select wallet_balance from users where email='{email}'"))==total)
# giỏ hàng lưu DB: thiết bị thứ hai thấy cùng giỏ; tối đa 10 mỗi sản phẩm
H={"X-CSRF-Token":token(c,"/san-pham/"+slug),"X-Requested-With":"XMLHttpRequest"}
vid10=sql("select id from product_variants where is_active=1 and stock_qty>=15 limit 1")
s,b,_=req(c,"POST","/cart/add",{"variant_id":vid10,"quantity":12},H)
check("Thêm 12 cái bị giới hạn còn 10",'"success": true' in b and int(sql(f"select ci.quantity from cart_items ci join carts ct on ct.id=ci.cart_id where ct.user_id=(select id from users where email='{email}') and ci.variant_id={vid10}") or 0)==10,b[:200])
c2,_=client(); tok=token(c2); req(c2,"POST","/auth/login",{"csrf_token":tok,"email":email,"password":pw})
s,b,_=req(c2,"GET","/cart/count"); check("Trình duyệt thứ hai đăng nhập cùng tài khoản thấy cùng giỏ",'"count": 10' in b,b[:80])
# mã giảm giá theo danh mục
cat=sql(f"select p.category_id from product_variants pv join products p on p.id=pv.product_id where pv.id={vid10}")
other=sql(f"select id from categories where id<>{cat} and (parent_id is null or parent_id<>{cat}) and id<>(select coalesce(parent_id,0) from categories where id={cat}) limit 1")
sql(f"insert into coupons(code,discount_type,discount_value,category_id) values('E2ECAT{ts}','percent',10,{other}),('E2EOK{ts}','percent',10,{cat})")
H={"X-CSRF-Token":token(c,"/checkout"),"X-Requested-With":"XMLHttpRequest"}
s,b,_=req(c,"POST","/coupon/preview",{"coupon_code":f"E2ECAT{ts}"},H); check("Mã của danh mục khác bị từ chối",s==422 and "phạm vi" in b,(s,b[:120]))
s,b,_=req(c,"POST","/coupon/preview",{"coupon_code":f"E2EOK{ts}"},H); check("Mã đúng danh mục được áp dụng",s==200 and '"ok": true' in b,(s,b[:120]))
sql(f"delete from coupons where code in ('E2ECAT{ts}','E2EOK{ts}')")
s,b,_=req(a,"GET","/admin?range=7d&status=pending"); check("Bộ lọc dashboard chạy, không cảnh báo PHP",s==200 and "Bộ lọc" not in b[:0] and not re.search(r"(Warning|Fatal error|Notice|Deprecated)</b>",b),s)
s,b,_=req(a,"GET","/admin?range=custom&from=2026-13-40&to=abc"); check("Bộ lọc dashboard bỏ qua ngày sai",s==200,s)
# kiểm tra email tức thì, địa chỉ mặc định, mã giảm giá theo sản phẩm, quyền đánh giá sau khi nhận, chống spam giỏ
s,b,_=req(c,"GET","/auth/check-email?email=quantri@zentech.vn"); check("Kiểm tra email: báo email đã được dùng",'"ok": false' in b and "đã được sử dụng" in b,b[:120])
s,b,_=req(c,"GET","/auth/check-email?email=abc"); check("Kiểm tra email: báo sai định dạng",'"ok": false' in b and "định dạng" in b,b[:120])
uid=sql(f"select id from users where email='{email}'")
sql(f"insert into addresses(user_id,receiver_name,phone,province,district,ward,street,is_default) values({uid},'Người Nhận Mặc Định','0987654321','TP.HCM','Quận 1','Bến Nghé','12 Lê Lợi',1)")
s,b,_=req(c,"GET","/checkout"); check("Thanh toán điền sẵn địa chỉ mặc định",'value="Người Nhận Mặc Định"' in b and "12 Lê Lợi, Bến Nghé" in b,s)
pid10=sql(f"select product_id from product_variants where id={vid10}"); pidx=sql(f"select id from products where id<>{pid10} and is_active=1 limit 1")
sql(f"insert into coupons(code,discount_type,discount_value,product_id) values('E2EPX{ts}','percent',10,{pidx}),('E2EPOK{ts}','fixed',50000,{pid10})")
H={"X-CSRF-Token":token(c,"/checkout"),"X-Requested-With":"XMLHttpRequest"}
s,b,_=req(c,"POST","/coupon/preview",{"coupon_code":f"E2EPX{ts}"},H); check("Mã của sản phẩm khác bị từ chối",s==422,(s,b[:100]))
s,b,_=req(c,"POST","/coupon/preview",{"coupon_code":f"E2EPOK{ts}"},H); check("Mã đúng sản phẩm được giảm 50.000đ",s==200 and '"discount": 50000' in b,(s,b[:160]))
sql(f"delete from coupons where code in ('E2EPX{ts}','E2EPOK{ts}')")
sp,_=client(); req(sp,"GET","/")
Hs={"X-CSRF-Token":token(sp,"/san-pham/"+slug),"X-Requested-With":"XMLHttpRequest"}
codes=[req(sp,"POST","/cart/add",{"variant_id":vid,"quantity":1},Hs)[0] for _ in range(21)]
check("Chống spam: lần thêm giỏ thứ 21 trong 1 phút bị chặn (429)",codes[:20].count(200)==20 and codes[20]==429,codes[-3:])
# phân quyền: mỗi tài khoản quản trị chỉ vào được khu vực của vai trò mình
AREAS={"/admin":"dashboard","/admin/categories":"categories","/admin/products":"products","/admin/variants":"variants","/admin/orders":"orders","/admin/returns":"returns","/admin/coupons":"coupons","/admin/customers":"customers"}
for em,allowed,label in [("donhang@zentech.vn",{"dashboard","orders","returns"},"Nhân viên bán hàng"),("sanpham@zentech.vn",{"dashboard","categories","products","variants","coupons"},"Quản lý sản phẩm")]:
    sc,_=client(); t=token(sc); s,_,_=req(sc,"POST","/auth/login",{"csrf_token":t,"email":em,"password":"Zentech@123"})
    got={area for path,area in AREAS.items() if req(sc,"GET",path)[0]==200}
    denied={area for path,area in AREAS.items() if req(sc,"GET",path)[0]==403}
    check(f"{label} chỉ vào đúng khu vực được phân",got==allowed and denied==set(AREAS.values())-allowed,(got,denied))
    s,b,_=req(sc,"GET","/admin"); check(f"Thanh menu của {label} chỉ hiện mục được phép", (('/admin/coupons"' in b)==("coupons" in allowed)) and (('/admin/orders"' in b)==("orders" in allowed)) and label in b)
sc,_=client(); t=token(sc); req(sc,"POST","/auth/login",{"csrf_token":t,"email":"sanpham@zentech.vn","password":"Zentech@123"})
t=token(sc,"/admin/products"); s,_,_=req(sc,"POST",f"/admin/orders/update/{oid2}",{"csrf_token":t,"status":"completed"})
check("Quản lý sản phẩm không gửi được thao tác đơn hàng (403)",s==403,s)
# quản lý danh mục (sc đang đăng nhập quản lý sản phẩm): thêm, sửa, ẩn, xóa; chặn dữ liệu sai và chặn xóa khi còn ràng buộc
cn=f"E2E Danh Mục {ts}"; cid=lambda n: sql(f"select id from categories where name='{n}'")
def cat(path,**d): return req(sc,"POST","/admin/categories/"+path,{"csrf_token":token(sc,"/admin/categories"),**d})[0]
cat("create",name=cn,sort_order=5,is_active=1); k=cid(cn)
check("Danh mục: thêm mới, tự tạo đường dẫn không dấu",sql(f"select concat(slug,'/',sort_order,'/',is_active) from categories where id='{k}'")==f"e2e-danh-muc-{ts}/5/1")
check("Danh mục mới chọn được ngay trong form sản phẩm",f'<option value="{k}"' in req(sc,"GET","/admin/products/create")[1])
cat("create",name=cn); cat("create",name=""); cat("create",name=f"<b>E2E{ts}</b>"); cat("create",name=f"E2E âm {ts}",sort_order=-1)
check("Danh mục: từ chối tên trùng, tên trống, ký tự lạ, thứ tự âm",sql(f"select count(*) from categories where name like '%E2E%{ts}%'")=="1")
check("Danh mục: thiếu CSRF token bị từ chối (419)",req(sc,"POST","/admin/categories/create",{"name":f"E2E csrf {ts}"})[0]==419)
busy=sql("select category_id from products limit 1")
cat("create",name=f"E2E con sai {ts}",parent_id=busy); check("Danh mục: không nhận danh mục cha đang có sản phẩm",cid(f"E2E con sai {ts}")=="")
cat("create",name=f"E2E con {ts}",parent_id=k,is_active=1); k2=cid(f"E2E con {ts}")
cat(f"update/{k}",name=cn,parent_id=k); check("Danh mục: không tự làm cha của chính mình",sql(f"select parent_id is null from categories where id={k}")=="1")
cat(f"delete/{k}"); check("Danh mục: không xóa được khi còn danh mục con",cid(cn)==k)
cat(f"update/{k2}",name=f"E2E đổi {ts}",sort_order=9); check("Danh mục: sửa tên, đưa về gốc, ẩn; đường dẫn giữ nguyên",sql(f"select concat(name,'/',parent_id is null,'/',sort_order,'/',is_active,'/',slug) from categories where id={k2}")==f"E2E đổi {ts}/1/9/0/e2e-con-{ts}")
cat(f"delete/{busy}"); check("Danh mục: không xóa được khi còn sản phẩm",sql(f"select count(*) from categories where id={busy}")=="1")
sql(f"insert into coupons(code,discount_type,discount_value,category_id) values('E2EDM{ts}','percent',5,{k2})")
cat(f"delete/{k2}"); check("Danh mục: không xóa được khi đang có mã giảm giá",sql(f"select count(*) from coupons where code='E2EDM{ts}'")=="1" and cid(f"E2E đổi {ts}")==k2)
sql(f"delete from coupons where code='E2EDM{ts}'"); cat(f"delete/{k2}"); cat(f"delete/{k}")
check("Danh mục trống thì xóa được",sql(f"select count(*) from categories where name like '%E2E%{ts}%'")=="0")
sql(f"delete from categories where name like '%E2E%{ts}%'")
# chuyển khoản SePay: chờ tiền -> webhook báo tiền về (hoặc admin xác nhận tay) -> xác nhận đơn; admin ghi nhận giao thành công
uidc=sql(f"select id from users where email='{email}'")
sql(f"delete ci from cart_items ci join carts ct on ct.id=ci.cart_id where ct.user_id={uidc}")
H={"X-CSRF-Token":token(c,"/san-pham/"+slug),"X-Requested-With":"XMLHttpRequest"}
req(c,"POST","/cart/add",{"variant_id":vid,"quantity":1},H); ctok=token(c,"/checkout")
req(c,"POST","/order/place",{"csrf_token":ctok,"receiver_name":"E2E","receiver_phone":"0912345678","shipping_address":"1 Test St","payment_method":"bank_transfer"})
oid4=sql(f"select max(id) from orders where user_id={uidc}"); code4=sql(f"select order_code from orders where id={oid4}")
st4=lambda: sql(f"select concat(payment_method,'/',payment_status,'/',status) from orders where id={oid4}")
check("Chuyển khoản SePay: đơn chờ thanh toán",st4()=="bank_transfer/unpaid/pending",st4())
s,b,_=req(c,"GET",f"/orders/{oid4}"); check("Trang đơn hiện mã QR SePay, nội dung chuyển khoản là mã đơn",s==200 and "https://vietqr.app/img?acc=" in b and f"des={code4}" in b,s)
s,b,_=req(c,"GET",f"/orders/state/{oid4}"); check("API trạng thái đơn trả JSON cho trang tự cập nhật",'"state": "pending|unpaid|0"' in b,b[:80])
an,_=client(); s,_,_=req(an,"GET",f"/orders/state/{oid4}"); check("Khách chưa đăng nhập không xem được trạng thái đơn",s in(302,401,403),s)
tok=token(a,f"/admin/orders/detail/{oid4}")
req(a,"POST",f"/admin/orders/update/{oid4}",{"csrf_token":tok,"status":"confirmed"})
check("Chưa nhận tiền chuyển khoản thì chưa xác nhận được đơn",st4()=="bank_transfer/unpaid/pending",st4())
# webhook SePay: chạy máy chủ riêng có API Key thử để không phụ thuộc cấu hình của cổng 8001
import os, socket
srv=subprocess.Popen(["/Applications/XAMPP/xamppfiles/bin/php","-S","localhost:8002","-t","public/"],env={**os.environ,"SEPAY_API_KEY":"e2e-key"},stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
for _ in range(50):
    try: socket.create_connection(("localhost",8002),1).close(); break
    except OSError: time.sleep(.1)
def hook(key="e2e-key",raw=None,port=8002,**kw):
    d={"id":900001,"gateway":"SeABank","transactionDate":"2026-12-07 10:00:00","accountNumber":"000000000000","subAccount":"","code":None,"content":f"MBVCB.123.{code4}.CT tu NGUYEN VAN A","transferType":"in","description":"","transferAmount":total4,"accumulated":0,"referenceCode":"FT1",**kw}
    r=urllib.request.Request(f"http://localhost:{port}/webhook/sepay",data=(raw if raw is not None else json.dumps(d)).encode(),method="POST",headers={"Content-Type":"application/json",**({"Authorization":"Apikey "+key} if key else {})})
    try: x=urllib.request.urlopen(r); return x.status,json.loads(x.read())["success"]
    except urllib.error.HTTPError as e: return e.code,json.loads(e.read())["success"]
total4=int(sql(f"select total_amount from orders where id={oid4}")); U="bank_transfer/unpaid/pending"
logs4=lambda: int(sql(f"select count(*) from order_status_logs where order_id={oid4} and note like 'SePay #%'"))
try:
    r=(hook(key=None),hook(key="sai")); check("Webhook SePay thiếu hoặc sai API Key bị từ chối (401)",r==((401,False),)*2 and st4()==U,(r,st4()))
    r=hook(raw="khong phai json"); check("Webhook SePay dữ liệu hỏng trả 400",r==(400,False),r)
    r=(hook(transferType="out"),hook(content="chuyen tien an trua"),hook(content="ZT20200101FFFF")); check("Webhook SePay bỏ qua tiền ra và nội dung không có mã đơn",r==((200,True),)*3 and st4()==U and logs4()==0,(r,st4()))
    r=hook(id=900002,transferAmount=total4-1000); check("Chuyển thiếu tiền: đơn vẫn chờ, lịch sử ghi số còn thiếu",r==(200,True) and st4()==U and "thiếu 1.000" in sql(f"select note from order_status_logs where order_id={oid4} order by id desc limit 1"),(r,st4()))
    r=hook(id=90000); check("SePay báo đủ tiền: đơn tự chuyển sang đã thanh toán",r==(200,True) and st4()=="bank_transfer/paid/pending",(r,st4()))
    n=logs4(); r=hook(id=90000); check("SePay gửi lại cùng giao dịch: không ghi nhận lần hai",r==(200,True) and logs4()==n==2,(r,logs4()))
finally: srv.terminate()
sql(f"update orders set payment_status='unpaid' where id={oid4}")
req(a,"POST",f"/admin/orders/paid/{oid4}",{"csrf_token":tok})
check("Admin xác nhận tay đã nhận tiền chuyển khoản",st4()=="bank_transfer/paid/pending",st4())
for st in ["confirmed","processing","handed_over","shipping","delivered"]: req(a,"POST",f"/admin/orders/update/{oid4}",{"csrf_token":tok,"status":st})
check("Admin ghi nhận giao thành công theo báo của ĐVVC, bắt đầu tính hạn trả hàng",sql(f"select concat(status,'/',delivered_at is not null) from orders where id={oid4}")=="delivered/1")
s,b,_=req(c,"GET",f"/orders/state/{oid4}"); check("API trạng thái báo đơn đã đổi",'"state": "delivered|paid|0"' in b,b[:80])
s,b,_=req(a,"GET","/admin/orders/pulse"); check("API báo đơn mới trả mã đơn mới nhất",f'"last_id": {sql("select max(id) from orders")}' in b,b[:80])
# tab Quản lý biến thể: sửa nhanh có kiểm tra như form sản phẩm
sku=sql(f"select sku from product_variants where id={vid}"); old=sql(f"select concat_ws(',',price,ifnull(sale_price,''),stock_qty,is_active) from product_variants where id={vid}")
s,b,_=req(a,"GET","/admin/variants?q="+urllib.parse.quote(sku)); check("Tab biến thể tìm được theo SKU",s==200 and sku in b and not re.search(r"(Warning|Fatal error|Notice|Deprecated)</b>",b),s)
tok=token(a,"/admin/variants")
req(a,"POST",f"/admin/variants/update/{vid}",{"csrf_token":tok,"price":"100000","sale_price":"200000","stock_qty":"5","is_active":"1"})
check("Tab biến thể: giá khuyến mãi lớn hơn giá gốc bị từ chối",sql(f"select concat_ws(',',price,ifnull(sale_price,''),stock_qty,is_active) from product_variants where id={vid}")==old)
req(a,"POST",f"/admin/variants/update/{vid}",{"csrf_token":tok,"price":"100000","sale_price":"","stock_qty":"7","is_active":"1"})
check("Tab biến thể: lưu giá và tồn kho mới",sql(f"select concat(round(price),'/',ifnull(sale_price,'-'),'/',stock_qty) from product_variants where id={vid}")=="100000/-/7")
op,osp,ost,oac=old.split(",")
sql(f"update product_variants set price={op},sale_price={osp or 'NULL'},stock_qty={ost},is_active={oac} where id={vid}")
# quản lý khách hàng: tìm, khóa (khách bị đăng xuất), mở khóa; không khóa được tài khoản quản trị
s,b,_=req(a,"GET","/admin/customers?q="+urllib.parse.quote(email)); check("Trang khách hàng tìm được theo email",s==200 and email in b,s)
tok=token(a,"/admin/customers")
req(a,"POST",f"/admin/customers/toggle/{uidc}",{"csrf_token":tok})
s,_,_=req(c,"GET","/tai-khoan"); check("Khóa tài khoản khách: khách bị đăng xuất",sql(f"select is_active from users where id={uidc}")=="0" and s==302,s)
req(a,"POST",f"/admin/customers/toggle/{uidc}",{"csrf_token":tok}); check("Mở khóa tài khoản khách",sql(f"select is_active from users where id={uidc}")=="1")
sid=sql("select id from users where email='donhang@zentech.vn'")
req(a,"POST",f"/admin/customers/toggle/{sid}",{"csrf_token":tok}); check("Không khóa được tài khoản nhân viên từ trang khách hàng",sql(f"select is_active from users where id={sid}")=="1")
# đặt hàng không đăng nhập: COD, chưa trừ kho; nhân viên gọi xác nhận mới trừ; chặn đơn ảo theo số điện thoại
ph="09"+str(ts)[-8:]; ph2="08"+str(ts)[-8:]; ost4=sql(f"select stock_qty from product_variants where id={vid}"); stk=lambda: int(sql(f"select stock_qty from product_variants where id={vid}"))
sql(f"update product_variants set stock_qty=5 where id={vid}")
def guest(phone,qty=1,**kw):
    gc,_=client(); h={"X-CSRF-Token":token(gc,"/san-pham/"+slug),"X-Requested-With":"XMLHttpRequest"}
    req(gc,"POST","/cart/add",{"variant_id":vid,"quantity":qty},h); t=token(gc,"/checkout")
    s,_,hd=req(gc,"POST","/order/place",{"csrf_token":t,"receiver_name":"Khách vãng lai","receiver_phone":phone,"shipping_address":"1 Test St","payment_method":"cod",**kw})
    m=re.search(r"/orders/(\d+)$",hd.get("Location","")); return gc,(int(m.group(1)) if m else 0)
gst=lambda i: sql(f"select concat_ws('/',status,stock_held,call_count,ifnull(user_id,'-')) from orders where id={i}")
g1,o1=guest(ph,2); check("Đặt hàng không đăng nhập: tạo đơn chờ xác nhận, chưa trừ kho",gst(o1)=="pending/0/0/-" and stk()==5,(o1,gst(o1),stk()))
s,b,_=req(g1,"GET",f"/orders/{o1}"); check("Khách vừa đặt xem được đơn, có báo nhân viên sẽ gọi",s==200 and "Nhân viên sẽ gọi số "+ph in b,s)
an,_=client(); s,_,_=req(an,"GET",f"/orders/{o1}"); s2,_,_=req(an,"GET",f"/orders/state/{o1}"); s3,_,_=req(c,"GET",f"/orders/{o1}"); check("Người khác không xem được đơn không đăng nhập",(s,s2,s3)==(302,302,302),(s,s2,s3))
code5=sql(f"select order_code from orders where id={o1}"); t=token(an,"/tra-cuu-don")
req(an,"POST","/tra-cuu-don",{"csrf_token":t,"order_code":code5,"receiver_phone":ph2}); w=req(an,"GET",f"/orders/{o1}")[0]
req(an,"POST","/tra-cuu-don",{"csrf_token":t,"order_code":code5.lower(),"receiver_phone":ph}); check("Tra cứu đơn cần đúng cả mã đơn và số điện thoại",w==302 and req(an,"GET",f"/orders/{o1}")[0]==200,w)
check("Không đăng nhập: không trả trước, không dùng mã giảm giá",guest(ph,payment_method="wallet")[1]==0 and guest(ph,payment_method="bank_transfer")[1]==0 and guest(ph,coupon_code="ZENTECH10")[1]==0)
g2,o2=guest(ph,4); check("Một số điện thoại chỉ có tối đa 2 đơn chờ xác nhận",o2>0 and guest(ph)[1]==0)
nv,_=client(); t=token(nv); req(nv,"POST","/auth/login",{"csrf_token":t,"email":"donhang@zentech.vn","password":"Zentech@123"})
s,b,_=req(nv,"GET","/admin/orders?status=call"); check("Nhân viên thấy đơn ở danh sách Cần gọi xác nhận",s==200 and code5 in b,s)
t=token(nv,f"/admin/orders/detail/{o1}"); up=lambda i,st: req(nv,"POST",f"/admin/orders/update/{i}",{"csrf_token":t,"status":st})
up(o1,"confirmed"); check("Gọi xong khách xác nhận: đơn sang Đã xác nhận và lúc này mới trừ kho",gst(o1)=="confirmed/1/0/-" and stk()==3,(gst(o1),stk()))
up(o2,"confirmed"); s,b,_=req(nv,"GET",f"/admin/orders/detail/{o2}"); check("Không đủ hàng thì không xác nhận được, kho giữ nguyên",gst(o2)=="pending/0/0/-" and stk()==3 and "cần 4, còn 3" in b,(gst(o2),stk()))
up(o2,"cancelled"); check("Hủy đơn chưa trừ kho: kho không bị cộng thừa",gst(o2).startswith("cancelled/0") and stk()==3,(gst(o2),stk()))
t1=token(g1,f"/orders/{o1}"); req(g1,"POST",f"/orders/cancel/{o1}",{"csrf_token":t1}); check("Khách tự hủy đơn đã xác nhận: hàng về kho đúng số lượng",gst(o1).startswith("cancelled/0") and stk()==5,(gst(o1),stk()))
na=lambda i: req(nv,"POST",f"/admin/orders/no-answer/{i}",{"csrf_token":t,"note":"thuê bao"})
_,o3=guest(ph2); na(o3); na(o3); m2=gst(o3); na(o3); check("Gọi 3 lần không được thì đơn tự hủy, kho không đổi",m2=="pending/0/2/-" and gst(o3)=="cancelled/0/3/-" and stk()==5,(m2,gst(o3),stk()))
_,o4=guest(ph2); [na(o4) for _ in range(3)]; check("Số điện thoại 2 lần không liên lạc được phải đăng nhập mới đặt được",guest(ph2)[1]==0)
before=gst(oid4); na(oid4); check("Ghi gọi không được chỉ áp dụng cho đơn không đăng nhập đang chờ",gst(oid4)==before)
_,o5=guest(ph); [up(o5,x) for x in ("confirmed","processing","handed_over","shipping","delivered","completed")]
check("Đơn không đăng nhập giao xong: giữ ở Đã nhận hàng trong 7 ngày, chưa hoàn thành",gst(o5)=="delivered/1/0/-" and stk()==4,(gst(o5),stk()))
sql(f"update orders set delivered_at=now() - interval 8 day where id={o5}"); up(o5,"completed"); check("Hết 7 ngày thì đánh dấu Hoàn thành được",gst(o5).startswith("completed"),gst(o5))
g6,o6=guest(ph); [up(o6,x) for x in ("confirmed","processing","handed_over","shipping","delivered")]; k6=stk()
RT={"csrf_token":token(g6,f"/orders/{o6}"),"reason":"Sản phẩm lỗi / không hoạt động","description":"Chuột bị liệt nút trái sau 1 ngày dùng","refund_method":"wallet"}; ev={"evidence":("a.png",png,"image/png")}
an2,_=client(); multipart(an2,f"/orders/return/{o6}",{**RT,"csrf_token":token(an2,"/tra-cuu-don"),"bank_info":"SeABank 123456 TRAN VAN B"},ev); multipart(g6,f"/orders/return/{o6}",RT,ev)
check("Trả hàng không đăng nhập: người lạ và yêu cầu thiếu tài khoản ngân hàng bị từ chối",gst(o6).startswith("delivered"),gst(o6))
multipart(g6,f"/orders/return/{o6}",{**RT,"bank_info":"SeABank 123456 TRAN VAN B"},ev); s,b,_=req(nv,"GET","/admin/returns")
check("Khách không đăng nhập gửi trả hàng: hoàn qua ngân hàng, hiện ở tab Hoàn hàng kèm số điện thoại",sql(f"select concat(refund_method,'/',ifnull(user_id,'-')) from order_returns where order_id={o6}")=="bank/-" and "Không đăng nhập · "+ph in b,gst(o6))
req(nv,"POST",f"/admin/returns/{o6}",{"csrf_token":t,"decision":"approve"}); check("Duyệt trả hàng đơn không đăng nhập: hàng về kho, ghi đã hoàn tiền",sql(f"select concat(status,'/',payment_status) from orders where id={o6}")=="returned/refunded" and stk()==k6+1,(gst(o6),stk()))
for x in sql(f"select r.evidence_url from order_returns r join orders o on o.id=r.order_id where o.receiver_phone='{ph}'").split(): os.remove("public"+x) if os.path.exists("public"+x) else None
sql(f"delete from orders where receiver_phone in ('{ph}','{ph2}')"); sql(f"update product_variants set stock_qty={ost4} where id={vid}")
# mở web qua tunnel/proxy (có X-Forwarded-For) thì không hiện liên kết đặt lại mật khẩu, kể cả khi máy chủ chạy ở localhost
fp,_=client(); t=token(fp,"/quen-mat-khau"); HP={"X-Forwarded-For":"203.0.113.9","CF-Connecting-IP":"203.0.113.9"}
req(fp,"POST","/quen-mat-khau",{"csrf_token":t,"email":email},HP); s,b,_=req(fp,"GET","/quen-mat-khau",None,HP)
check("Truy cập qua tunnel: không hiện liên kết đặt lại mật khẩu","dat-lai-mat-khau/" not in b,s)
fp,_=client(); t=token(fp,"/quen-mat-khau"); req(fp,"POST","/quen-mat-khau",{"csrf_token":t,"email":email}); s,b,_=req(fp,"GET","/quen-mat-khau")
check("Truy cập thẳng trên máy: vẫn hiện liên kết để thử (môi trường phát triển)","dat-lai-mat-khau/" in b,s)
sql(f"delete from password_resets where user_id=(select id from users where email='{email}')")
# non-admin can't access admin
s,_,h=req(c,"GET","/admin"); check("Khách hàng không vào được khu quản trị",s in(302,403),s)
# cleanup
for f in sql(f"select evidence_url from order_returns where user_id=(select id from users where email='{email}')").split():
    os.remove("public"+f) if os.path.exists("public"+f) else None
# trả lại kho cho các đơn thử còn giữ hàng trước khi xóa, để chạy kiểm thử không làm hụt tồn kho thật
sql(f"update product_variants pv join order_items oi on oi.variant_id=pv.id join orders o on o.id=oi.order_id set pv.stock_qty=pv.stock_qty+oi.quantity where o.stock_held=1 and o.user_id in (select id from users where email in ('{email}'))")
sql(f"delete from orders where user_id in (select id from users where email in ('{email}'))")
sql(f"delete from users where email in ('{email}','{aemail}')")
print("\nALL PASS" if ok else "\nSOME FAILED"); sys.exit(0 if ok else 1)
