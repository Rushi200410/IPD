from fpdf import FPDF

project_title = "Water Level Management using ESP32"

sections_content = {
    "ABSTRACT": (
        "This project presents a water level management system using the ESP32 microcontroller. "
        "The system is designed to monitor water levels in real-time using ultrasonic sensors "
        "and transmit the data wirelessly. The goal is to prevent overflow or dry-run conditions "
        "in tanks or reservoirs, making it suitable for smart agriculture, home automation, or "
        "industrial fluid management."
    ),
    "INTRODUCTION": (
        "Water is a precious resource, and effective management is essential in residential, "
        "agricultural, and industrial domains. Manual water monitoring often leads to wastage or "
        "inconveniences due to overflow or shortage. The ESP32-based smart water level system "
        "addresses this issue by providing a reliable, automated solution for water monitoring "
        "and control."
    ),
    "LITERATURE REVIEW": (
        "Previous systems utilized basic float sensors or manual measurement, which were not "
        "scalable or precise. Recent developments with IoT and microcontrollers, like Arduino "
        "and ESP8266, provided partial automation. The ESP32 offers better connectivity, speed, "
        "and versatility. Studies show ultrasonic sensors offer reliable non-contact measurement, "
        "making them ideal for such implementations."
    ),
    "METHODOLOGY/THEORY": (
        "The system uses an ultrasonic sensor (HC-SR04) to detect water levels. The ESP32 processes "
        "sensor data and takes action based on thresholds. The output can be displayed using LEDs or "
        "relayed to a mobile/web dashboard. The system can also include a temperature/humidity sensor "
        "to monitor environmental conditions, all integrated through the ESP32's Wi-Fi capability."
    ),
    "Working Principle": (
        "The ultrasonic sensor sends pulses to detect the distance to the water surface. The ESP32 "
        "calculates the distance based on the time taken for the echo to return and converts it to "
        "a water level percentage. Based on predefined thresholds, LEDs or relays are triggered."
    ),
    "Block Diagram/ Circuit Diagram/Flow chart": (
        "Block Diagram:\n"
        "Ultrasonic Sensor --> ESP32 --> LED Display / Web Server --> User\n\n"
        "Circuit Diagram:\n"
        "VCC and GND of sensors connected to ESP32 power pins, Trigger and Echo pins connected "
        "to ESP32 GPIOs."
    ),
    "RESULT": (
        "The ESP32-based system successfully detects and transmits water level data. Real-time "
        "monitoring and threshold-based alerts were validated. It performs consistently and can "
        "be powered via USB or battery."
    ),
    "FUTURE SCOPE": (
        "Future developments may include integration with mobile apps, automatic water pump control, "
        "cloud storage of data, and AI-based prediction for water usage."
    ),
    "BUDGET SHEET": (
        "1. ESP32 - INR 350\n"
        "2. Ultrasonic Sensor - INR 100\n"
        "3. Jumper Wires - INR 50\n"
        "4. Breadboard - INR 100\n"
        "5. LEDs/Resistors - INR 50\n"
        "Total Budget: INR 650"
    ),
    "APPLICATIONS": (
        "1. Smart water tank systems\n"
        "2. Agricultural irrigation monitoring\n"
        "3. Industrial fluid monitoring\n"
        "4. Residential water management systems"
    ),
    "REFERENCES": (
        "1. ESP32 Official Documentation\n"
        "2. HC-SR04 Datasheet\n"
        "3. IoT-based Smart Water Monitoring Research Papers\n"
        "4. TutorialsPoint IoT with ESP32 Guide"
    )
}

class PDF(FPDF):
    def header(self):
        self.set_font("Arial", "B", 12)
        self.cell(0, 10, project_title, ln=True, align="C")
        self.ln(10)

    def chapter_title(self, title):
        self.set_font("Arial", "B", 12)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 6, title, 0, 1, "L", 1)
        self.ln(2)

    def chapter_body(self, body):
        self.set_font("Arial", "", 11)
        self.multi_cell(0, 8, body)
        self.ln()

pdf = PDF()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()

for section, content in sections_content.items():
    pdf.chapter_title(section)
    pdf.chapter_body(content)

pdf.output("Water_Level_Management_Report.pdf")
