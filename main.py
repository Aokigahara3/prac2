import sys

def main():
    data = sys.argv
    result = {}
    for item in data:
        if item.startswith('--'):
            key = item.replace('--','').split('=')[0]
            value = item.split('=')[1]
            if key == 'mode':
                if value not in ['test', 'real']:
                    print('ошибка mode должен быть test или real')
                    exit(0)
            result[key] = item.split('=')[1]
    #print (result)

    for key, value in result.items():
        print (key, value, sep=': ')

if __name__ == '__main__':
    main()


#  python main.py --name=ndfd --url=https://google.com --mode=test --version=1.0.0 --output=result.txt