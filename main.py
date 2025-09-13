import cv2
import matplotlib.pyplot as plt

def widthLines(imagePath, filename):
    image = cv2.imread(r"C:\Users\osziz\OneDrive\Desktop\Viktor\AI_project\Annotations_Project" + f"\{imagePath}")
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    height, width, _ = image_rgb.shape

    #Set the start and end points for the arrows
    arrow_start = (20, height - (height - 50))
    arrow_end = (width - 20, height - (height - 50))
    height_label_position = ((width - 300) // 2, 100)

    #Set the text point
    font = cv2.FONT_HERSHEY_SIMPLEX
    textWidth = width // 2
    textHeight = height - (height - 100)
    textPoint = (textWidth, textHeight)

    cv2.arrowedLine(image_rgb, arrow_start, arrow_end, (0, 178, 255), 3, tipLength=0.05)
    cv2.arrowedLine(image_rgb, arrow_end, arrow_start, (0, 178, 255), 3, tipLength=0.05)
    cv2.putText(image_rgb, f"Width: {width}px", height_label_position, font, 2, (0, 178, 255), 2, cv2.LINE_AA)

    cv2.imwrite(r"C:\Users\osziz\OneDrive\Desktop\Viktor\AI_project\\Annotations_Project\Output_Image" + f"\{filename}", cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR))
    plt.imshow(image_rgb)
    plt.title("Annotated Image")
    plt.axis("off")
    plt.show()

widthLines(r"Original_Images\example.jpg", "Image1.jpg")
widthLines(r"Original_Images\example2.jpg", "Image2.jpg")