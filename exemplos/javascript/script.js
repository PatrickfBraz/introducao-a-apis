// URL base da API da Câmara dos Deputados
// Lembrandoi que dadosabertos.camara.leg.br é o dómino oficial da API
// /api/v2 é um prefixo comum para todas as requisições que é responsável por versionar a API
const apiUrl = 'https://dadosabertos.camara.leg.br/api/v2';

// Endpoint que queremos acessar (neste caso, para listar os deputados)
// Você pode mudar esse endpoint para outros disponíveis na documentação da API
// Veja a documentação completa em: https://dadosabertos.camara.leg.br/swagger/api.html
const endpoint = '/deputados';

// Monta a URL completa da requisição
const fullUrl = `${apiUrl}${endpoint}`;

// Função assíncrona para buscar os dados
// Usamos async/await para lidar com operações assíncronas de forma mais simples
// A função fetch é nativa do JavaScript moderno e está disponível em ambientes como navegadores e Node.js (a partir da versão 18)
// Você pode usar seu navegador ou Node.js para executar este código
async function fetchDeputados() {
  console.log(`Buscando dados de: ${fullUrl}`);

  try {
      // Faz a requisição GET para a API usando fetch
      // Usamos o GET porque estamos buscando dados. Lembre-se de que outras operações podem usar POST, PUT, DELETE, etc.
      // Adicionamos o header 'Accept' para garantir que a resposta seja no formato JSON
      // O uso do await faz com que o código espere a resposta da requisição antes de continuar
      // Se o await não for usado, o código continuaria imediatamente, possivelmente antes da resposta chegar pois o
      // javascript retorna uma Promise (ous eja, uma promessa de que a resposta virá no futuro)
    const response = await fetch(fullUrl, {
      method: 'GET',
      headers: {
        // A API da Câmara recomenda o header 'Accept' para garantir o formato JSON
        'Accept': 'application/json'
      }
    });

    // Verifica se a requisição foi bem-sucedida (status 200-299)
    // Se não for, lança um erro que será capturado pelo bloco catch
    if (!response.ok) {
      throw new Error(`Erro na requisição: ${response.status} ${response.statusText}`);
    }

    // Converte a resposta para o formato JSON
    // Se não lembra do que é JSON, veja no arquivo README.md do repositório
    const data = await response.json();

    // Loga os dados recebidos no console
    console.log('Dados recebidos com sucesso:');
    console.log(data);

  } catch (error) {
    // Captura e loga qualquer erro que ocorra durante o processo
    console.error('Ocorreu um erro ao buscar os dados:', error);
  }
}

// Chama a função para executar a busca
fetchDeputados();