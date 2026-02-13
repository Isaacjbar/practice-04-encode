// Encrypted API client - wraps fetch with AES-256 encrypt/decrypt

function getCookie(name) {
  const value = `; ${document.cookie}`;
  const parts = value.split(`; ${name}=`);
  if (parts.length === 2) return parts.pop().split(";").shift();
  return "";
}

const ApiClient = {
  async request(url, method, data = null) {
    const options = {
      method: method,
      headers: {
        "Content-Type": "application/json",
        "X-Encrypted": "true",
        "X-CSRFToken": getCookie("csrftoken"),
      },
      credentials: "same-origin",
    };

    if (data) {
      const encrypted = CryptoUtils.encrypt(data);
      options.body = JSON.stringify({ data: encrypted });

      // Log for demonstration
      console.log("── Request to", url, "──");
      console.log("Plain:", JSON.stringify(data));
      console.log("Encrypted:", encrypted);
    }

    const response = await fetch(url, options);
    const responseJson = await response.json();

    // Decrypt response if it has encrypted data
    if (responseJson.data) {
      console.log("── Response from", url, "──");
      console.log("Encrypted:", responseJson.data);
      const decrypted = CryptoUtils.decrypt(responseJson.data);
      console.log("Decrypted:", decrypted);
      return { ok: response.ok, data: decrypted };
    }

    return { ok: response.ok, data: responseJson };
  },

  get(url) {
    return this.request(url, "GET");
  },
  post(url, data) {
    return this.request(url, "POST", data);
  },
};
