# M-Pesa STK Push Payload Demo

File: `mpesastkpush.js`

Serializes an M-Pesa STK Push request payload with `JSON.stringify()` and parses a simulated Daraja response with `JSON.parse()`.

## Sample Output
```text
Serialized payload:
{"business_shortcode":"174379","phone_number":"254712345678","amount":1500,...}

Backend response:
Code: 0
Message: Success. Request accepted for processing
```
