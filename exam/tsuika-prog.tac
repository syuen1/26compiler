    n := 10
    m := 0
    v := 0
    r := 0
    s := 0
    label L1
    t1 := v < n
    if not t1 goto L2
    r := v
    s := 0
    label L5
    t2 := r < n
    if not t2 goto L3
    t := s + 2
    s := t
    t3 := s >= m
    if not t3 goto L4
    m := s
    label L4
    u := r + 1
    r := u
    goto L5
    label L3
    k := v + 1
    v := k
    goto L1
    label L2
    a := m
