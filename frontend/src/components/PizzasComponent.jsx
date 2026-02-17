import React, {useEffect, useState} from 'react';
import {pizzaService} from "../services/pizzaService";
import {PizzaComponent} from "./PizzaComponent";
import {socketService} from "../services/socketService";

const PizzasComponent = () => {
    // 1. Обов'язково залишаємо стан
    const [pizzas, setPizzas] = useState([]);
    const [trigger, setTrigger] = useState(null)

    useEffect(() => {
        pizzaService.getAll()
            .then(({data}) => {
                console.log("Дані з сервера:", data);
                const pizzasArray = data.results || data;

                if (Array.isArray(pizzasArray)) {
                    setPizzas(pizzasArray);
                } else {
                    console.error("Отримані дані не є масивом:", data);
                    setPizzas([]);
                }
            })
            .catch(err => {
                console.error("Помилка запиту:", err);
                setPizzas([]);
            });
    }, [trigger]);
    useEffect(() => {
        socketInit().then()
    }, []);
    const socketInit= async ()=>{
        const {pizzas} = await socketService();
        const client = await pizzas();
        client.onopen= ()=>{
            'Pizza socket connected'
            client.send(JSON.stringify({
                action:'subscribe_to_pizza_model_changes',
                request_id:new Date().getTime()
            }))
        }

        client.onmessage=({data})=>{
            console.log(data);
            setTrigger(prev=>!prev)

        }


    }
    return (
        <div>
            {pizzas && pizzas.length > 0 ? (
                pizzas.map(pizza => <PizzaComponent key={pizza.id} pizza={pizza}/>)
            ) : (
                <p>Піци не знайдені або завантажуються...</p>
            )}
        </div>
    );
};

export default PizzasComponent;