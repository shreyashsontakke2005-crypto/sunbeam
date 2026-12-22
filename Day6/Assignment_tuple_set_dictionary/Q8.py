# 8. Tuple Creation
# - Create a tuple containing 10 numbers.
# - Display the first and last elements.
# - Display the tuple in reverse order.
# - Find its length.

def tuple():
    tp1=(1,2,3,4,5,6,7,8,9,10)
    print(f"Numbers : {tp1}")
    v1,*v2,v3=tp1
    print(f"v1={v1},v3={v3}")
    tp2=()
    for i in tp1:
        tp2=(i,)+tp1
    print(f"The tuple in reverse order : {tp2}")
    print(f"The tuple length : {len(tp1)}")
tuple()
