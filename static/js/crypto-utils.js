// AES-256-CBC encryption/decryption using CryptoJS
// Key and IV MUST match the backend (config/settings.py)

const AES_KEY = CryptoJS.enc.Utf8.parse("A1B2C3D4E5F6G7H8I9J0K1L2M3N4O5P6");
const AES_IV = CryptoJS.enc.Utf8.parse("1234567890ABCDEF");

const CryptoUtils = {
  encrypt(plainObject) {
    const jsonString = JSON.stringify(plainObject);
    const encrypted = CryptoJS.AES.encrypt(jsonString, AES_KEY, {
      iv: AES_IV,
      mode: CryptoJS.mode.CBC,
      padding: CryptoJS.pad.Pkcs7,
    });
    return encrypted.toString(); // base64
  },

  decrypt(ciphertextB64) {
    const decrypted = CryptoJS.AES.decrypt(ciphertextB64, AES_KEY, {
      iv: AES_IV,
      mode: CryptoJS.mode.CBC,
      padding: CryptoJS.pad.Pkcs7,
    });
    const jsonString = decrypted.toString(CryptoJS.enc.Utf8);
    return JSON.parse(jsonString);
  },
};
