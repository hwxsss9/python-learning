scorebiao = []

while True:
    text = input('请输入成绩（输入q退出）：')
    if text == 'q':
        break
    try:
        score = int(text)
        scorebiao.append(score)
    except ValueError:
        print('请输入数字')
        continue
if len(scorebiao) > 0:
    print('你一共输入了', len(scorebiao), '个成绩：')
    zuigao = scorebiao[0]
    for score in scorebiao:
        if score > zuigao:
            zuigao = score
    print("最高分",zuigao)
    zuidi = scorebiao[0]
    for score in scorebiao:
        if score < zuidi:
            zuidi = score
    print('最低分',zuidi)
else:
    print('没有输入成绩')