try:
    f = open("demofile.txt", "w")
    try:
        f.write("Hi I am Saiyash")
    except:
        print("Something went wrong when writing to the file")
    finally:
        f.close()
except:
    print("Something went wrong when opening the file")