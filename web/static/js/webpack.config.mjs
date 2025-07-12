import MonacoWebpackPlugin from "monaco-editor-webpack-plugin"
import { fileURLToPath } from "url";

export default {
    entry: './src/index.js',
    mode: 'development',
    output: {
        path: fileURLToPath(new URL("./dist", import.meta.url)),
        filename: 'bundle.js',
    },
    module: {
        rules: [
            {
                test: /\.css$/,
                use: [
                    'style-loader',
                    {
                        loader: 'css-loader',
                        options: { importLoaders: 1 }
                    },
                    'postcss-loader'
                ]
            },
            { test: /\.ttf$/, type: 'asset/resource' },
            { test: /\.txt$/, type: 'asset/source' },
        ]
    },
    plugins: [new MonacoWebpackPlugin()]
};