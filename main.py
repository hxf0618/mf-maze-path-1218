import os

def solve(data):
    out = []
    trans = bytes.maketrans(b"\n", b"#")
    for chunk in data.split(b"\n\n"):
        if not chunk:
            continue
        if chunk[-1] != 10:
            chunk += b"\n"
        w = chunk.find(10) + 1  # row stride, newline becomes a wall
        wall = b"#" * w
        grid = wall + chunk.translate(trans) + wall
        s = grid.find(83)  # S
        e = grid.find(69)  # E
        vis = bytearray(len(grid))
        vis[s] = 1
        vis[e] = 2
        fa = [s]
        fb = [e]
        da = 0
        db = 0
        ans = -1
        while fa and fb:
            if len(fa) <= len(fb):
                nxt = []
                ap = nxt.append
                for u in fa:
                    n = u - w
                    v = vis[n]
                    if v:
                        if v == 2:
                            ans = da + db + 1
                            break
                    elif grid[n] != 35:
                        vis[n] = 1
                        ap(n)
                    n = u + w
                    v = vis[n]
                    if v:
                        if v == 2:
                            ans = da + db + 1
                            break
                    elif grid[n] != 35:
                        vis[n] = 1
                        ap(n)
                    n = u - 1
                    v = vis[n]
                    if v:
                        if v == 2:
                            ans = da + db + 1
                            break
                    elif grid[n] != 35:
                        vis[n] = 1
                        ap(n)
                    n = u + 1
                    v = vis[n]
                    if v:
                        if v == 2:
                            ans = da + db + 1
                            break
                    elif grid[n] != 35:
                        vis[n] = 1
                        ap(n)
                if ans >= 0:
                    break
                fa = nxt
                da += 1
            else:
                nxt = []
                ap = nxt.append
                for u in fb:
                    n = u - w
                    v = vis[n]
                    if v:
                        if v == 1:
                            ans = da + db + 1
                            break
                    elif grid[n] != 35:
                        vis[n] = 2
                        ap(n)
                    n = u + w
                    v = vis[n]
                    if v:
                        if v == 1:
                            ans = da + db + 1
                            break
                    elif grid[n] != 35:
                        vis[n] = 2
                        ap(n)
                    n = u - 1
                    v = vis[n]
                    if v:
                        if v == 1:
                            ans = da + db + 1
                            break
                    elif grid[n] != 35:
                        vis[n] = 2
                        ap(n)
                    n = u + 1
                    v = vis[n]
                    if v:
                        if v == 1:
                            ans = da + db + 1
                            break
                    elif grid[n] != 35:
                        vis[n] = 2
                        ap(n)
                if ans >= 0:
                    break
                fb = nxt
                db += 1
        out.append(str(ans))
    return ("\n".join(out) + "\n").encode()

def main():
    try:
        name = os.listdir("/input")[0]
    except (FileNotFoundError, IndexError):
        import sys
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
        return
    with open("/input/" + name, "rb") as f:
        data = f.read()
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name.rsplit(".", 1)[0] + ".out", "wb") as f:
        f.write(solve(data))

if __name__ == "__main__":
    main()
