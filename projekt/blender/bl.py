import socket, json, itertools, os
_c=itertools.count()
def call(t, **params):
    s=socket.create_connection(('127.0.0.1',9876),timeout=float(os.environ.get("BL_TIMEOUT", 120)))
    msg=json.dumps({"id":str(next(_c)),"type":t,"params":params})+"\n"
    s.sendall(msg.encode())
    buf=b""
    while b"\n" not in buf:
        d=s.recv(65536)
        if not d: break
        buf+=d
    s.close()
    r=json.loads(buf.split(b"\n")[0])
    return r
if __name__=='__main__':
    import sys
    print(json.dumps(call(sys.argv[1], **json.loads(sys.argv[2] if len(sys.argv)>2 else '{}')))[:1500])
