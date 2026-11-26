// Sensortest: laat elke 0,2 s zien wat beide detectiepinnen lezen.
// Pinnen zoals in freefall.ino (versie Boris): START = pin 2, STOP = pin 4, voeding = pin 8.
// 1 = straal vrij, 0 = straal onderbroken. Seriele monitor op 9600 baud.

void setup() {
  pinMode(8, OUTPUT);
  digitalWrite(8, HIGH);        // voeding
  pinMode(2, INPUT_PULLUP);     // START
  pinMode(4, INPUT_PULLUP);     // STOP
  Serial.begin(9600);
}

void loop() {
  Serial.print("pin2 (START) = ");
  Serial.print(digitalRead(2));
  Serial.print("   pin4 (STOP) = ");
  Serial.println(digitalRead(4));
  delay(200);
}
