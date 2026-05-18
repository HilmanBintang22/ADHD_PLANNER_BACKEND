const getTasks = async (req,res)=>{

    res.json([
        {
            id:1,
            judul:"Belajar Backend"
        }
    ]);

};

const createTask = async (req,res)=>{

    res.json({
        message:"Task dibuat"
    });

};

const updateTask = async (req,res)=>{

    res.json({
        message:"Task diupdate"
    });

};

const deleteTask = async (req,res)=>{

    res.json({
        message:"Task dihapus"
    });

};

module.exports = {
    getTasks,
    createTask,
    updateTask,
    deleteTask
};