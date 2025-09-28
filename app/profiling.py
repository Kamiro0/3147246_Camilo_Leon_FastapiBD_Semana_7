import cProfile, pstats, io, time

def simulated_work(n=50):
    s = 0
    for i in range(n):
        time.sleep(0.005)
        s += i * i
    return s

def profile_run():
    pr = cProfile.Profile()
    pr.enable()
    simulated_work(200)
    pr.disable()
    s = io.StringIO()
    ps = pstats.Stats(pr, stream=s).sort_stats('cumulative')
    ps.print_stats(20)
    print(s.getvalue())

if __name__ == '__main__':
    profile_run()
