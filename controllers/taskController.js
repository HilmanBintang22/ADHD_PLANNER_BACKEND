const updateTask = async (req,res)=>{

    try{

        const id = req.params.id;

        const data = req.body;

        res.json({
            message:"Update task berhasil",
            id:id,
            data:data
        });

    }catch(error){

        res.status(500).json({
            error:error.message
        });

    }

};