const { ApolloServer } = require('apollo-server');

async function startServer() {
    const server = new ApolloServer();
    try {
        const { url } = await server.listen({ port: 4000 });
        console.log(`🚀 Server ready at ${url}`);
    } catch (error) {
        console.log('Failed to start server:', error);
    }
}

startServer();
