# 보이지 않는 Edge로 페이지를 열어 점검 코드를 돌리고 결과를 받는다: head.py <페이지> <점검 js>
import http.server,sys,threading,subprocess,tempfile,os
page,js,port=sys.argv[1],open(sys.argv[2],encoding='utf-8').read(),int(sys.argv[3]); done=threading.Event()
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a): super().__init__(*a,directory='.')
    def log_message(s,*a): pass
    def do_GET(s):
        if s.path=='/_t/':
            b=(open(page+'/index.html',encoding='utf-8').read()+'<script>(async()=>{let r;try{r=await(async()=>{'+js+'})()}catch(e){r="ERR "+e.stack}fetch("/r",{method:"POST",body:JSON.stringify(r,null,1)})})()</script>').encode()
            s.send_response(200); s.send_header('Content-Type','text/html; charset=utf-8'); s.end_headers(); s.wfile.write(b)
        else: super().do_GET()
    def do_POST(s): print(s.rfile.read(int(s.headers['Content-Length'])).decode()); s.send_response(200); s.end_headers(); done.set()
v=http.server.ThreadingHTTPServer(('127.0.0.1',port),H); threading.Thread(target=v.serve_forever,daemon=True).start()
sys.stdout.reconfigure(encoding='utf-8')
p=subprocess.Popen(['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','--headless=new','--disable-gpu','--mute-audio','--remote-debugging-port=0','--window-size=1200,900','--user-data-dir='+tempfile.mkdtemp(dir=os.environ['S']),f'http://127.0.0.1:{port}/_t/'],stderr=subprocess.DEVNULL)
print('시간 초과') if not done.wait(65) else None; p.terminate()
